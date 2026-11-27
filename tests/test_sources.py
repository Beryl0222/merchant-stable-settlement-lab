"""检查离线资料的格式、引用和业务时点。"""
from pathlib import Path
import unittest

from inspect_inputs import read_table


DATA = Path(__file__).resolve().parents[1] / "data"
FIELDS = {
    'merchant_terms': ['merchant', 'contract', 'active', 'fee_bps', 'reserve_bps', 'hold_days', 'cash_ccy'],
    'invoices': ['invoice', 'merchant', 'created', 'quote_expires', 'value', 'options'],
    'wallet_credit': ['credit', 'network', 'asset', 'from_wallet', 'seen', 'units', 'references', 'replaces'],
    'confirmation': ['evt', 'credit', 'at', 'state'],
    'refund_requests': ['refund', 'invoice', 'at', 'value'],
    'payouts': ['fact', 'at', 'owner', 'ref', 'context', 'asset', 'units', 'kind', 'network'],
}


class InputBundleTest(unittest.TestCase):
    def test_csv_contract(self):
        self.assertEqual({p.stem for p in DATA.glob("*.csv")}, set(FIELDS))
        for name, expected in FIELDS.items():
            with self.subTest(table=name):
                fields, rows = read_table(DATA, name)
                self.assertEqual(fields, expected)
                self.assertTrue(rows)
                self.assertTrue(all(None not in row and None not in row.values() for row in rows))

    def test_related_source_records(self):
        _, records = read_table(DATA, 'refund_requests')
        refunds = {row['refund']: row for row in records}
        _, records = read_table(DATA, 'confirmation')
        states = {row['evt']: row for row in records}
        _, records = read_table(DATA, 'wallet_credit')
        credits = {row['credit']: row for row in records}
        _, records = read_table(DATA, 'invoices')
        invoices = {row['invoice']: row for row in records}
        _, records = read_table(DATA, 'payouts')
        payouts = {row['fact']: row for row in records}
        self.assertLess(refunds['R1']['at'], states['T4']['at'])
        self.assertGreater(credits['W3']['seen'], invoices['I1']['quote_expires'])
        self.assertLess(credits['W3']['seen'], invoices['I2']['quote_expires'])
        self.assertEqual(payouts['P3']['network'], credits['W2']['network'])
        self.assertEqual(payouts['P5']['network'], credits['W1']['network'])
        self.assertNotEqual(credits['W4']['network'], credits['W5']['network'])
        self.assertEqual(credits['W4']['asset'], credits['W5']['asset'])
        self.assertEqual(credits['W4']['from_wallet'], credits['W5']['from_wallet'])


if __name__ == "__main__":
    unittest.main()
