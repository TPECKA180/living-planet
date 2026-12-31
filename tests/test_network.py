import json
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Thread
from http.server import BaseHTTPRequestHandler, HTTPServer
import unittest
from unittest.mock import patch

from planet.brain import Brain
from planet.configuration import DEFAULTS, save_config
from planet.local_model import LocalModelRuntime
from planet.network import PROVIDERS, connection, endpoint, probe


class NetworkTests(unittest.TestCase):
    def test_address_rules(self):
        self.assertEqual(endpoint('192.168.1.4:8000'), 'http://192.168.1.4:8000/v1')
        self.assertEqual(endpoint('https://host.example/api/chat/completions/'), 'https://host.example/api')
        for address in ('http://example.org', 'ftp://host', 'https://key@host', 'https://host?q=1'):
            with self.assertRaises(ValueError):
                endpoint(address)
        with self.assertRaises(ValueError):
            connection('10.0.0.1:8080', 'model', 'key')

    def test_profiles(self):
        self.assertEqual(len(PROVIDERS), 10)
        for host in PROVIDERS.values():
            config = connection(host, 'example', 'test-key')
            with patch('planet.network.open_remote') as send:
                send.side_effect = TimeoutError
                with self.assertRaises(RuntimeError):
                    probe(config)
                request = send.call_args.args[0]
                self.assertEqual(request.full_url, host + '/chat/completions')
                self.assertEqual(request.get_header('Authorization'), 'Bearer test-key')
                self.assertEqual(json.loads(request.data)['model'], 'example')

    def test_http_and_stream(self):
        requests = []

        class Handler(BaseHTTPRequestHandler):
            def do_POST(self):
                payload = json.loads(self.rfile.read(int(self.headers['Content-Length'])))
                requests.append((self.path, self.headers['Authorization'], payload))
                self.send_response(200)
                self.send_header('Content-Type', 'text/event-stream' if payload['stream'] else 'application/json')
                self.end_headers()
                if payload['stream']:
                    self.wfile.write(b'data: {"choices":[{"delta":{"content":"OK"}}]}\n\ndata: [DONE]\n\n')
                else:
                    self.wfile.write(b'{"choices":[{"message":{"content":"OK"}}]}')

            def log_message(self, *args):
                pass

        with HTTPServer(('127.0.0.1', 0), Handler) as server:
            worker = Thread(target=server.serve_forever)
            worker.start()
            try:
                config = connection(f'127.0.0.1:{server.server_port}', 'test', 'test-key')
                probe(config)
                result = Brain(config).stream_request(dict(model='test', stream=True, messages=[]))
                self.assertEqual(result['choices'][0]['message']['content'], 'OK')
                self.assertEqual(requests[0][2]['messages'], [{'role':'user','content':'Reply with OK.'}])
                for path, key, payload in requests:
                    self.assertEqual(path, '/v1/chat/completions')
                    self.assertEqual(key, 'Bearer test-key')
            finally:
                server.shutdown()
                worker.join()

    def test_runtime_and_session(self):
        config = dict(DEFAULTS, **connection('https://example.org', 'test', 'test-key'))
        with TemporaryDirectory() as folder:
            runtime = LocalModelRuntime(Path(folder))
            runtime.start(config)
            self.assertTrue(runtime.ready())
            self.assertIsNone(runtime.process)
            save_config(folder, config)
            self.assertNotIn('test-key', (Path(folder)/'config.json').read_text(encoding='utf-8'))
            self.assertEqual(config['api_key'], 'test-key')
            runtime.stop()
            self.assertFalse(runtime.ready())


    def test_change_mode_in_settings(self):
        from planet.dialogs import Dialog, edit_settings
        config = dict(DEFAULTS, model='test.gguf', language='ru')
        with TemporaryDirectory() as folder:
            models = Path(folder)/'models'
            models.mkdir()
            (models/'test.gguf').touch()
            events = iter(['remote', 'preset:0', 'save'])
            def drive(dialog):
                action = next(events)
                if action == 'save':
                    dialog.fields['model']['value'] = 'example'
                    dialog.fields['api_key']['value'] = 'test-key'
                return [action]
            with patch.object(Dialog, 'events', drive):
                self.assertTrue(edit_settings(folder, config))
            self.assertEqual(config['model_source'], 'remote')
            self.assertEqual(config['api_key'], 'test-key')
            self.assertEqual(config['max_tokens'], 4096)
            self.assertNotIn('test-key', (Path(folder)/'config.json').read_text(encoding='utf-8'))
            events = iter([['local'],['save']])
            with patch.object(Dialog, 'events', side_effect=events):
                self.assertTrue(edit_settings(folder, config))
            self.assertEqual(config['model'], 'test.gguf')
            self.assertEqual(config['max_tokens'], DEFAULTS['max_tokens'])
            self.assertEqual(config['api_key'], '')
