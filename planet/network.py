"""Opt-in OpenAI-compatible chat endpoints, independent of the bundled server."""
from ipaddress import ip_address
from urllib.parse import urlsplit
from urllib.request import HTTPRedirectHandler, build_opener

PROVIDERS = {
    'OpenAI · GPT': 'https://api.openai.com/v1',
    'Anthropic · Claude': 'https://api.anthropic.com/v1',
    'Google · Gemini': 'https://generativelanguage.googleapis.com/v1beta/openai',
    'DeepSeek': 'https://api.deepseek.com/v1',
    'xAI · Grok': 'https://api.x.ai/v1',
    'Mistral AI': 'https://api.mistral.ai/openai/v1',
    'Alibaba · Qwen': 'https://dashscope-intl.aliyuncs.com/compatible-mode/v1',
    'Moonshot · Kimi': 'https://api.moonshot.ai/v1',
    'Groq': 'https://api.groq.com/openai/v1',
    'OpenRouter': 'https://openrouter.ai/api/v1',
}


def endpoint(address):
    address = address.strip().rstrip('/')
    if '://' not in address:
        address = 'http://' + address
    parts = urlsplit(address)
    if (parts.scheme not in ('http', 'https') or not parts.hostname or parts.username is not None
            or parts.query or parts.fragment or any(c.isspace() or c in '\\?#' for c in address)
            or parts.port == 0):
        raise ValueError('HTTP(S) URL / IP:port')
    if parts.scheme == 'http':
        try:
            ip = ip_address(parts.hostname)
            trusted = ip.is_loopback or (ip.is_private and not ip.is_unspecified and not ip.is_link_local)
        except ValueError:
            trusted = parts.hostname == 'localhost'
        if not trusted:
            raise ValueError('HTTPS required')
    if address.endswith('/chat/completions'):
        address = address[:-len('/chat/completions')]
    return address if urlsplit(address).path else address + '/v1'


def connection(address, model, key):
    host = endpoint(address)
    model = model.strip()
    key = key.strip()
    if not model or any(ord(c) < 32 for c in model):
        raise ValueError('Model ID')
    if any(not 33 <= ord(c) <= 126 for c in key):
        raise ValueError('API key')
    if key and host.startswith('http://') and urlsplit(host).hostname not in ('localhost', '127.0.0.1', '::1'):
        raise ValueError('HTTPS required for API keys')
    if host in PROVIDERS.values() and not key:
        raise ValueError('API key required')
    return dict(model_source='remote', host=host, model=model, api_key=key,
                manage_model_context=False, strict_state_isolation=False)


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def open_remote(request, timeout):
    return build_opener(NoRedirect()).open(request, timeout=timeout)


def chat_payload(config, payload):
    """Keep local inference options out of requests to hosted providers."""
    result = payload.copy()
    host = config['host']
    if host in PROVIDERS.values():
        result.pop('response_format', None)
        result.pop('stream_options', None)
    if host == PROVIDERS['OpenAI · GPT']:
        result['max_completion_tokens'] = result.pop('max_tokens')
        if result['model'].startswith(('o1', 'o3', 'o4', 'gpt-5')):
            result.pop('temperature', None)
    return result


def probe(settings):
    from .brain import Brain
    brain = Brain(dict(settings, timeout=15, response_max_bytes=1048576))
    result = brain.request('/chat/completions', dict(model=settings['model'], stream=False,
                           messages=[dict(role='user', content='Reply with OK.')], max_tokens=64))
    choices = result.get('choices') if isinstance(result, dict) else None
    if not isinstance(choices, list) or not choices or not isinstance(choices[0], dict):
        raise ValueError('Missing choices')
    message = choices[0].get('message')
    if not isinstance(message, dict) or not message.get('content'):
        raise ValueError('Empty response')
