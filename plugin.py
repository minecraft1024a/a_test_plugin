"""
a_test_plugin 插件主类
"""

from src.app.plugin_system.api.log_api import get_logger
from src.core.components.base import BasePlugin
from src.core.components.loader import register_plugin

from .components.configs.config import Config
from .components.plus_command.example_command import ExampleCommand

logger = get_logger("a_test_plugin")


@register_plugin
class ATestPluginPlugin(BasePlugin):
    """
    a_test_plugin 插件
    """

    plugin_name = "a_test_plugin"
    plugin_version = "1.0.0"
    plugin_author = "Your Name"
    plugin_description = "a_test_plugin 插件"
    configs = [Config]

    def get_components(self) -> list[type]:
        """获取插件内所有组件类

        Returns:
            list[type]: 插件内所有组件类的列表
        """
        return [ExampleCommand]
