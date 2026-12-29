import pytest

from module_resources.examples.json import logging_config as json_logging_config
from module_resources.examples.yaml import logging_config as yaml_logging_config


@pytest.mark.parametrize('config', [json_logging_config, yaml_logging_config], ids=['json', 'yaml'])
def test_dict_preserves_nested_resources(config):
    formatter = config.formatters.simple
    format_string = formatter.format

    # The invalid namedtuple field '__main__' makes loggers fall back to a dict.
    loggers = config.loggers
    assert isinstance(loggers, dict)
    original_loggers = loggers.copy()
    main_logger = loggers['__main__']
    level = main_logger.level
    handlers = main_logger.handlers.copy()

    for _ in range(2):
        converted = dict(config)

        assert config.formatters.simple is formatter
        assert formatter.format == format_string
        assert config.loggers is loggers
        assert loggers['__main__'] is main_logger
        assert loggers == original_loggers
        assert main_logger.level == level
        assert main_logger.handlers == handlers

        assert converted['formatters']['simple'] == {'format': format_string}
        assert converted['loggers']['__main__']['level'] == level


def test_json_and_yaml_are_identical_dicts():
    assert dict(json_logging_config) == dict(yaml_logging_config)


def test_top_level_properties_are_importable():
    from module_resources.examples.json.logging_config import formatters as json_logging_formatters
    from module_resources.examples.yaml.logging_config import formatters as yaml_logging_formatters

    assert dict(json_logging_formatters) == dict(yaml_logging_formatters)
