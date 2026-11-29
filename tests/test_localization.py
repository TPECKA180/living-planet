import json
import tempfile
import unittest
from datetime import date
from pathlib import Path
from unittest.mock import patch

from planet.localization import LANGUAGES, Localization, detect_system_language
from planet.configuration import load_config
from planet.configuration import open_help
from planet.engine import World
from planet.brain import Brain

ROOT = Path(__file__).resolve().parents[1]

class _TranslatingBrain(Brain):
    def complete(self, prompt, context, model):
        return {key: 'A measured diplomatic statement.' for key in context['texts']}

class LocalizationTests(unittest.TestCase):
    def test_every_supported_language_loads_starter_menu_and_ai_prompt(self):
        for code in LANGUAGES:
            with self.subTest(language=code):
                loc = Localization(ROOT, code)
                self.assertEqual(loc.language, code)
                self.assertTrue(loc.t('menu.run'))
                self.assertTrue(loc.t('interface.subtitle'))
                self.assertTrue(loc.t('settings.model_label'))
                self.assertTrue(loc.t('launcher.create'))
                self.assertTrue(loc.t('ai.output_language'))
                self.assertNotEqual(loc.t('game.resource.food'),'game.resource.food')
                self.assertNotEqual(loc.t('game.tab.decision'),'game.tab.decision')
                self.assertFalse(loc.load_errors)

    def test_missing_key_uses_english_and_is_reported(self):
        loc = Localization(ROOT, 'fr')
        self.assertEqual(loc.t('menu.run'), 'Observer')
        self.assertEqual(loc.t('missing.example'), 'missing.example')
        self.assertIn('missing.example', loc.missing_keys)

    def test_language_fallback_and_switch_are_safe(self):
        loc = Localization(ROOT, 'un-supported')
        self.assertEqual(loc.language, 'en')
        self.assertEqual(loc.set_language('ja'), 'ja')
        self.assertEqual(loc.t('menu.run'), '観察')

    def test_plural_rules_cover_russian_and_singular_languages(self):
        ru=Localization(ROOT,'ru')
        en=Localization(ROOT,'en')
        self.assertEqual(ru.t('game.stats.population',count=1),'1 житель')
        self.assertEqual(ru.t('game.stats.population',count=3),'3 жителя')
        self.assertEqual(ru.t('game.stats.population',count=5),'5 жителей')
        self.assertEqual(en.t('game.stats.population',count=1),'1 resident')
        self.assertEqual(en.t('game.stats.population',count=2),'2 residents')
    def test_number_and_date_formatting(self):
        self.assertEqual(Localization(ROOT, 'en').number(12345.6, 1), '12,345.6')
        self.assertEqual(Localization(ROOT, 'de').number(12345.6, 1), '12.345,6')
        self.assertEqual(Localization(ROOT, 'fr').number(12345.6, 1), '12\u202f345,6')
        self.assertEqual(Localization(ROOT, 'ja').date(date(2026, 11, 28)), '2026年11月28日')

    def test_population_summary_uses_one_localized_count_phrase(self):
        for code in LANGUAGES:
            loc=Localization(ROOT,code)
            population=loc.t('game.stats.population',count=3)
            summary=loc.t('game.stats.summary',cells=25,population=population,technologies=4)
            self.assertIn(population,summary)

    def test_cjk_fonts_are_bundled_and_renderable(self):
        import pygame
        pygame.font.init()
        samples={'zh-CN':'简体中文','ja':'日本語','ko':'한국어'}
        for code,sample in samples.items():
            with self.subTest(language=code):
                path=Localization(ROOT,code).font_path()
                self.assertIsNotNone(path)
                self.assertTrue(path.is_file())
                font=pygame.font.Font(str(path),18)
                self.assertGreater(font.size(sample)[0],0)

    def test_system_locale_detection_maps_supported_regions(self):
        with patch('planet.localization.system_locale.getlocale', return_value=('pt_BR', 'UTF-8')), patch.dict('os.environ', {'LC_ALL':'', 'LC_MESSAGES':'', 'LANG':''}):
            self.assertEqual(detect_system_language(), 'pt-BR')
        with patch('planet.localization.system_locale.getlocale', return_value=('zh_CN', 'UTF-8')), patch.dict('os.environ', {'LC_ALL':'', 'LC_MESSAGES':'', 'LANG':''}):
            self.assertEqual(detect_system_language(), 'zh-CN')

    def test_existing_config_preserves_model_preferences_while_adding_language(self):
        with tempfile.TemporaryDirectory() as folder:
            path=Path(folder)/'config.json'
            path.write_text(json.dumps({'language':'de','manager_model':'local-manager','api_key':'kept-local','strict_state_isolation':True}),encoding='utf-8')
            config=load_config(folder)
            self.assertEqual(config['language'],'de')
            self.assertEqual(config['manager_model'],'local-manager')
            self.assertEqual(config['api_key'],'kept-local')
            self.assertTrue(config['strict_state_isolation'])

    def test_selected_language_translation_changes_free_text_but_not_action_ids(self):
        brain=_TranslatingBrain({'language':'en'})
        original={'thinking':'Предложение для страны.', 'notes':'Сохраняем доверие.', 'plan':'Действуем осторожно.', 'actions':[{'type':'declare_war','args':{'reason':'Подтверждённая угроза.'}}]}
        localized=brain.russify(original,'local-model')
        self.assertEqual(localized['actions'][0]['type'],'declare_war')
        self.assertEqual(localized['actions'][0]['args']['reason'],'A measured diplomatic statement.')
        self.assertEqual(original['actions'][0]['args']['reason'],'Подтверждённая угроза.')
        self.assertEqual(localized['thinking'],'A measured diplomatic statement.')

    def test_language_setting_does_not_change_world_snapshot(self):
        world = World(size=24, count=2)
        before = world.data()
        Localization(ROOT, 'ru').set_language('it')
        self.assertEqual(world.data(), before)

    def test_local_help_has_a_route_for_every_language(self):
        from tools.build_manual import generate
        generate()
        for code in LANGUAGES:
            path = ROOT / 'docs' / 'index.html' if code == 'ru' else ROOT / 'docs' / 'i18n' / code / 'index.html'
            content = path.read_text(encoding='utf-8')
            self.assertIn(f'<html lang="{code}">', content)
            self.assertIn('manual-language', content)
            self.assertNotIn('href="#doc-README">English', content)
            with patch('webbrowser.open') as open_browser:
                self.assertTrue(open_help(ROOT, code))
                self.assertTrue(open_browser.call_args.args[0].endswith(path.name if code == 'ru' else f'{code}/index.html'))

    def test_relations_and_industry_windows_resolve_all_catalog_keys(self):
        import pygame
        from planet.industry_window import IndustryView
        from planet.relations_window import RelationsView
        world=World(size=24,count=2,seed=105)
        for code in LANGUAGES:
            with self.subTest(language=code):
                relations=RelationsView(world,world.states[0].id,code)
                relations.draw()
                self.assertFalse(relations.i18n.missing_keys,relations.i18n.missing_keys)
                industry=IndustryView(world,world.states[0].id,code)
                industry.draw()
                self.assertFalse(industry.i18n.missing_keys,industry.i18n.missing_keys)
        pygame.quit()

if __name__ == '__main__':
    unittest.main()
