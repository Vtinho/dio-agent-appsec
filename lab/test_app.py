import unittest

from lab.app_corrigido import criar_banco, login


class LoginTests(unittest.TestCase):
    def setUp(self):
        self.con = criar_banco()

    def tearDown(self):
        self.con.close()

    def test_valid_credentials_authenticate(self):
        self.assertTrue(login(self.con, "admin", "segredo123"))

    def test_invalid_credentials_are_denied(self):
        self.assertFalse(login(self.con, "admin", "senha-incorreta"))

    def test_quote_in_username_is_treated_as_data(self):
        self.assertFalse(login(self.con, "usuario'", "qualquer"))


if __name__ == "__main__":
    unittest.main()
