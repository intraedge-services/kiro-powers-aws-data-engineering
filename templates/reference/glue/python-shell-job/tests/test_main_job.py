"""Unit tests for Python Shell Glue job."""

import pytest
from unittest.mock import MagicMock, patch
from src.main_job import execute_operation, load_secrets


class TestExecuteOperation:
    """Tests for the main operation function."""

    def test_returns_result_dict(self):
        """Test that operation returns expected result structure."""
        session = MagicMock()
        config = MagicMock()
        config.get.return_value = None
        logger = MagicMock()

        result = execute_operation(
            session=session,
            operation="test-op",
            config=config,
            secrets={},
            logger=logger,
        )

        assert "records_processed" in result
        assert "summary" in result
        assert result["records_processed"] >= 0


class TestLoadSecrets:
    """Tests for secrets loading."""

    def test_returns_empty_when_no_secret_name(self):
        """Test that empty dict returned when no secret configured."""
        session = MagicMock()
        config = MagicMock()
        config.get.return_value = None
        logger = MagicMock()

        result = load_secrets(session, config, logger)
        assert result == {}

    @patch("src.main_job.boto3")
    def test_loads_secret_from_secrets_manager(self, mock_boto3):
        """Test that secrets are loaded from Secrets Manager."""
        session = MagicMock()
        client = MagicMock()
        session.client.return_value = client
        client.get_secret_value.return_value = {
            "SecretString": '{"username": "admin", "password": "secret123"}'
        }

        config = MagicMock()
        config.get.return_value = "my-secret"
        logger = MagicMock()

        result = load_secrets(session, config, logger)

        assert result["username"] == "admin"
        client.get_secret_value.assert_called_once_with(SecretId="my-secret")
