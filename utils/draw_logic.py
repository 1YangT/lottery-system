"""
抽签逻辑模块
功能：实现随机抽取、批量抽取、重置等核心逻辑
"""

import random
import copy


class DrawSystem:
    """抽签系统核心类"""

    def __init__(self, names=None):
        """初始化抽签系统

        Args:
            names (list, optional): 初始名单列表. Defaults to None.
        """
        self.all_names = names if names else []
        self.drawn_names = []

    @property
    def remaining_names(self):
        """获取剩余待抽名单"""
        return [name for name in self.all_names if name not in self.drawn_names]

    def has_remaining(self):
        """检查是否还有剩余人员"""
        return len(self.remaining_names) > 0

    def draw_single(self):
        """单次抽取

        Returns:
            str: 抽中的名字，如果没有剩余则返回None
        """
        if not self.has_remaining():
            return None

        name = random.choice(self.remaining_names)
        self.drawn_names.append(name)
        return name

    def draw_batch(self, count=1):
        """批量抽取

        Args:
            count (int, optional): 抽取人数. Defaults to 1.

        Returns:
            list: 抽中的名字列表
        """
        results = []
        remaining = self.remaining_names.copy()

        if count > len(remaining):
            count = len(remaining)

        for _ in range(count):
            if not remaining:
                break
            name = random.choice(remaining)
            results.append(name)
            self.drawn_names.append(name)
            remaining.remove(name)

        return results

    def add_names(self, names):
        """添加名单

        Args:
            names (list): 要添加的名字列表
        """
        for name in names:
            if name.strip() and name not in self.all_names:
                self.all_names.append(name.strip())

    def remove_name(self, name):
        """移除名字

        Args:
            name (str): 要移除的名字
        """
        if name in self.all_names:
            self.all_names.remove(name)
            if name in self.drawn_names:
                self.drawn_names.remove(name)

    def reset_drawn(self):
        """重置抽签池（保留名单，清空已抽）"""
        self.drawn_names = []

    def clear_all(self):
        """清空全部数据"""
        self.all_names = []
        self.drawn_names = []

    def get_statistics(self):
        """获取统计信息

        Returns:
            dict: 统计信息字典
        """
        return {
            "total": len(self.all_names),
            "remaining": len(self.remaining_names),
            "drawn": len(self.drawn_names),
            "progress": 0 if len(self.all_names) == 0 else
                        round(len(self.drawn_names) / len(self.all_names) * 100, 2)
        }
