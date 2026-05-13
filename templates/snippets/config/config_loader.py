"""Configuration loader for AWS Glue jobs.

Handles argument parsing (getResolvedOptions) and optional
extended configuration from S3.
"""

import json
import sys
from typing import Any, Optional

import boto3
from awsglue.utils import getResolvedOptions


class ConfigLoader:
    """Load and manage job configuration from multiple sources.

    Supports hybrid pattern:
    - Essential args via Glue getResolvedOptions
    - Extended config from S3 JSON file (optional)

    Args:
        argv: sys.argv from job invocation.
        required_args: List of required argument names.
    """

    def __init__(self, argv: list, required_args: Optional[list] = None) -> None:
        self._args = self._parse_args(argv, required_args or [])
        self._extended_config: Optional[dict] = None

    def get(self, key: str, default: Any = None) -> Any:
        """Get a configuration value.

        Args:
            key: Configuration key name.
            default: Default value if key not found.

        Returns:
            Configuration value or default.
        """
        return self._args.get(key, default)

    def get_required(self, key: str) -> Any:
        """Get a required configuration value.

        Args:
            key: Configuration key name.

        Returns:
            Configuration value.

        Raises:
            ConfigurationError: If key is not found.
        """
        value = self._args.get(key)
        if value is None:
            from common.error_handling.base_error_handler import ConfigurationError
            raise ConfigurationError(f"Required argument missing: {key}")
        return value

    def load_extended_config(self, s3_path: str) -> dict:
        """Load extended configuration from S3 JSON file.

        Args:
            s3_path: S3 path to JSON config file.

        Returns:
            Parsed configuration dictionary.
        """
        if self._extended_config is not None:
            return self._extended_config

        s3 = boto3.client("s3")
        bucket, key = self._parse_s3_path(s3_path)
        response = s3.get_object(Bucket=bucket, Key=key)
        self._extended_config = json.loads(response["Body"].read().decode("utf-8"))
        return self._extended_config

    def as_dict(self) -> dict:
        """Return all configuration as a dictionary."""
        return dict(self._args)

    def _parse_args(self, argv: list, required: list) -> dict:
        """Parse Glue job arguments."""
        try:
            return getResolvedOptions(argv, required)
        except Exception:
            # Fallback for testing outside Glue
            args = {}
            for i, arg in enumerate(argv):
                if arg.startswith("--") and i + 1 < len(argv):
                    key = arg[2:]
                    args[key] = argv[i + 1]
            return args

    @staticmethod
    def _parse_s3_path(s3_path: str) -> tuple:
        """Parse s3://bucket/key into (bucket, key)."""
        path = s3_path.replace("s3://", "")
        parts = path.split("/", 1)
        return parts[0], parts[1] if len(parts) > 1 else ""
