import unittest
from unittest.mock import patch, Mock

from doi_service import lookup_doi, DOILookupError
from app import app

class TestDOILookup(unittest.TestCase):

    @patch("doi_service.requests.get")
    def test_lookup_valid_doi(self, mock_get):
        mock_response = Mock()
        mock_response.json.return_value = {"message": 
                {"DOI": "10.1234/example",
                "title": ["Test article"],
                "author": [
                    {"given": "John", "family": "Smith"},
                    {"given": "Jane", "family": "Doe"}],
                "issued": {"date-parts": [[2024, 5]]},
                "container-title": ["Test Journal"],
                "page": "10-20",
                "volume": "5"}}
        mock_get.return_value = mock_response

        result = lookup_doi("10.1234/example")

        self.assertEqual(result["title"], "Test article")
        self.assertEqual(result["author"], "John Smith and Jane Doe")
        self.assertEqual(result["year"], "2024")
        self.assertEqual(result["month"], "May")
        self.assertEqual(result["journal"], "Test Journal")
        self.assertEqual(result["pages"], "10-20")
        self.assertEqual(result["volume"], "5")

    @patch("doi_service.requests.get")
    def test_lookup_doi_url(self, mock_get):
        mock_response = Mock()
        mock_response.json.return_value = {"message": 
                {"DOI": "10.1234/example",
                "title": ["Test article"]}}
        mock_get.return_value = mock_response

        lookup_doi("https://doi.org/10.1234/example")

        self.assertEqual(
            mock_get.call_args[0][0],
            "https://api.crossref.org/works/10.1234/example")

    def test_invalid_doi(self):
        with self.assertRaises(DOILookupError):
            lookup_doi("not-a-doi")

    @patch("doi_service.requests.get")
    def test_doi_not_found(self, mock_get):
        mock_response = Mock()
        mock_response.raise_for_status.side_effect = (__import__("requests").HTTPError("404 Not Found"))
        mock_get.return_value = mock_response

        with self.assertRaises(DOILookupError):
            lookup_doi("10.1234/does-not-exist")

    @patch("doi_service.requests.get")
    def test_network_error(self, mock_get):
        mock_get.side_effect = (__import__("requests").ConnectionError("Connection failed"))

        with self.assertRaises(DOILookupError):
            lookup_doi("10.1234/example")


class TestDOIEndpoint(unittest.TestCase):

    def setUp(self):
        app.config["TESTING"] = True
        self.client = app.test_client()

    @patch("app.lookup_doi")
    def test_successful_lookup(self, mock_lookup):
        mock_lookup.return_value = {
            "doi": "10.1234/example",
            "title": "Test article",
            "author": "John Smith",
            "year": "2024",
            "journal": "Test Journal",
            "pages": "10-20",
            "volume": "5",
            "month": "May"}

        response = self.client.post("/lookup_doi", json={"doi": "10.1234/example"})

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json["title"], "Test article")

    def test_missing_doi(self):
        response = self.client.post("/lookup_doi", json={"doi": ""})

        self.assertEqual(response.status_code, 400)
        self.assertIn("error", response.json)

    @patch("app.lookup_doi")
    def test_invalid_doi(self, mock_lookup):
        mock_lookup.side_effect = DOILookupError("Invalid DOI format")

        response = self.client.post("/lookup_doi", json={"doi": "invalid"})

        self.assertEqual(response.status_code, 400)
        self.assertEqual(response.json["error"], "Invalid DOI format")


if __name__ == "__main__":
    unittest.main()
