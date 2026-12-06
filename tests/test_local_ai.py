import json
import unittest
from unittest.mock import patch

from app.local_ai import DEFAULT_LOCAL_MODEL, LocalAIError, ask_local_command_ai


class FakeResponse:
    def __init__(self, payload):
        self.payload = json.dumps(payload).encode()

    def __enter__(self):
        return self

    def __exit__(self, *_args):
        return False

    def read(self):
        return self.payload


class LocalAITests(unittest.TestCase):
    @patch('app.local_ai.urllib.request.urlopen')
    def test_chat_uses_local_model_and_returns_text(self, urlopen):
        urlopen.side_effect = [
            FakeResponse({'models': [{'name': DEFAULT_LOCAL_MODEL}]}),
            FakeResponse({'message': {'role': 'assistant', 'content': 'Hello from local AI.'}}),
        ]
        answer = ask_local_command_ai([{'role': 'user', 'content': 'Hello'}])
        self.assertEqual(answer, 'Hello from local AI.')
        request = urlopen.call_args_list[1].args[0]
        self.assertEqual(request.full_url, 'http://127.0.0.1:11434/api/chat')
        payload = json.loads(request.data.decode())
        self.assertEqual(payload['model'], DEFAULT_LOCAL_MODEL)
        self.assertFalse(payload['stream'])
        self.assertEqual(payload['messages'][-1]['content'], 'Hello')

    @patch('app.local_ai.urllib.request.urlopen')
    def test_missing_model_gives_local_setup_guidance(self, urlopen):
        urlopen.return_value = FakeResponse({'models': []})
        with self.assertRaisesRegex(LocalAIError, 'ollama pull'):
            ask_local_command_ai([{'role': 'user', 'content': 'Hello'}])


if __name__ == '__main__':
    unittest.main()