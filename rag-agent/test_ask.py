import unittest
from langchain_core.language_models.fake_chat_models import FakeListChatModel
from ask import GuideAgent, UNKNOWN


class GuideTest(unittest.TestCase):
    def setUp(self):
        self.agent = GuideAgent('guide.md')

    def test_retrieval(self):
        answer, sources, _ = self.agent.answer('How long can I borrow a laptop?')
        self.assertIn('seven days', answer)
        self.assertEqual(sources[0], 'Borrowing equipment')

    def test_retry(self):
        _, sources, trace = self.agent.answer('computer')
        self.assertIn('rewrite + search', trace)
        self.assertEqual(sources, ['Borrowing equipment'])

    def test_no_match(self):
        answer, sources, _ = self.agent.answer('cafeteria prices')
        self.assertEqual((answer, sources), (UNKNOWN, []))

    def test_generation_chain(self):
        model = FakeListChatModel(responses=['Two hours.'])
        result, sources, trace = self.agent.answer('study room', model)
        self.assertEqual((result, trace[-1]), ('Two hours.', 'generate'))
        self.assertEqual(sources[0], 'Study rooms')
