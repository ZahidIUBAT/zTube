import unittest
from verify_release import signer_digest, verify_pin

class SigningTests(unittest.TestCase):
    def test_one_signer(self):
        self.assertEqual('a' * 64, signer_digest('Signer #1 certificate SHA-256 digest: ' + 'A' * 64 + '\n'))
    def test_missing_or_multiple_signers_fail(self):
        for value in ['', 'bad', 'Signer #1 certificate SHA-256 digest: ' + 'a' * 64 + '\nSigner #2 certificate SHA-256 digest: ' + 'b' * 64 + '\n']:
            with self.assertRaises(ValueError): signer_digest(value)
    def test_sdk_targeted_signer_format(self):
        line = 'Signer (minSdkVersion=24, maxSdkVersion=32) certificate SHA-256 digest: ' + 'a' * 64 + '\n'
        self.assertEqual('a' * 64, signer_digest(line))
    def test_repeated_scheme_records_share_one_certificate(self):
        line = 'Signer #1 certificate SHA-256 digest: ' + 'a' * 64 + '\n'
        self.assertEqual('a' * 64, signer_digest(line * 2))
    def test_current_build_tools_v2_signer_format(self):
        line = 'V2 Signer: certificate SHA-256 digest: ' + 'a' * 64 + '\n'
        self.assertEqual('a' * 64, signer_digest(line))
    def test_different_scheme_signers_are_rejected(self):
        lines = 'V2 Signer: certificate SHA-256 digest: ' + 'a' * 64 + '\n'
        lines += 'V3 Signer: certificate SHA-256 digest: ' + 'b' * 64 + '\n'
        with self.assertRaises(ValueError): signer_digest(lines)
    def test_pin_matches(self):
        verify_pin('a' * 64, 'A' * 64 + '\n')
    def test_changed_or_invalid_pin_fails(self):
        for pin in ['b' * 64, 'not-a-hash']:
            with self.assertRaises(ValueError): verify_pin('a' * 64, pin)
    def test_missing_pin_fails_closed(self):
        with self.assertRaises(ValueError): verify_pin('a' * 64, '')

if __name__ == '__main__': unittest.main()
