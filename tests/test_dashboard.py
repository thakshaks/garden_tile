"""Run with python -m unittest discover -s tests -p test_dashboard.py."""
import os
from unittest import TestCase
from unittest.mock import patch

from monitoring import dashboard as m


class MonitoringTests(TestCase):
    @patch.object(m, 'compose', return_value='GET /hidden HTTP/1.1" 404 0\nGET / HTTP/1.1" 502 0')
    def test_traffic(self, command):
        self.assertEqual(m.traffic(), {'total':2, 'client':1, 'server':1})

    @patch.dict(os.environ, INPUT_USD_PER_M='2', OUTPUT_USD_PER_M='10')
    @patch.object(m, 'compose', return_value='garden_tokens input=100 output=50\n'
                  '"POST /analyse/ HTTP/1.1" 200 OK\n"POST /analyse/ HTTP/1.1" 504 Timeout')
    def test_tokens(self, command):
        self.assertEqual(m.ai(), {'calls':2, 'failures':1, 'input tokens':100,
                                 'output tokens':50, 'estimated USD':0.0007})

    def test_memory(self):
        self.assertEqual(m.memory('1.5GiB'),1536)
        self.assertEqual(m.memory('128MiB'),128)

    @patch.object(m, 'compose', side_effect=OSError('private diagnostic'))
    def test_offline(self, command):
        data=m.collect()
        self.assertIn('Services unavailable',data['alerts'])
        self.assertNotIn('private diagnostic',str(data))
        self.assertIsNone(data['cpu'])
