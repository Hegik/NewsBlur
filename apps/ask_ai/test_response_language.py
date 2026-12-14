from django.test import SimpleTestCase, override_settings

from apps.ask_ai.providers import GeminiProvider
from apps.ask_ai.response_language import LANGUAGE_NOTE, add_language_instruction


class ResponseLanguageTest(SimpleTestCase):
    def test_unset_passes_messages_through(self):
        messages = [{"role": "user", "content": "hi"}]
        with override_settings(AI_RESPONSE_LANGUAGE=None):
            self.assertIs(add_language_instruction(messages), messages)

    def test_appends_to_existing_system_message_once(self):
        messages = [{"role": "system", "content": "Summarize."}, {"role": "user", "content": "x"}]
        once = add_language_instruction(messages, "Deutsch")
        self.assertTrue(once[0]["content"].startswith("Summarize."))
        self.assertIn(LANGUAGE_NOTE.format(language="Deutsch"), once[0]["content"])
        self.assertEqual(add_language_instruction(once, "Deutsch"), once)
        self.assertEqual(messages[0]["content"], "Summarize.")

    def test_inserts_system_message_when_missing(self):
        result = add_language_instruction([{"role": "user", "content": "x"}], "Deutsch")
        self.assertEqual(result[0]["role"], "system")
        self.assertEqual(len(result), 2)

    def test_provider_methods_are_wrapped(self):
        self.assertTrue(hasattr(GeminiProvider.generate, "__wrapped__"))
        self.assertTrue(hasattr(GeminiProvider.stream_response, "__wrapped__"))
