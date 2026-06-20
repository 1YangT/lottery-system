"""
数据管理模块
功能：处理名单的读取、保存等文件操作
"""

import os
import json


class DataManager:
    """数据管理器"""

    def __init__(self):
        """初始化数据管理器"""
        current_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        self.data_dir = os.path.join(current_dir, "data")
        self.names_file = os.path.join(self.data_dir, "names.txt")
        self.drawn_file = os.path.join(self.data_dir, "drawn.json")

        os.makedirs(self.data_dir, exist_ok=True)

        if not os.path.exists(self.names_file):
            self._create_default_names()

    def _create_default_names(self):
        """创建默认名单"""
        default_names = [
            "张三", "李四", "王五", "赵六", "孙七",
            "周八", "吴九", "郑十", "钱十一", "刘十二",
            "陈十三", "杨十四", "黄十五", "周十六", "吴十七"
        ]
        self.save_names(default_names)

    def load_names(self):
        """加载名单

        Returns:
            list: 名单列表
        """
        if os.path.exists(self.names_file):
            with open(self.names_file, "r", encoding="utf-8") as f:
                content = f.read()
                names = [n.strip() for n in content.split("\n") if n.strip()]
                return names
        return []

    def save_names(self, names):
        """保存名单

        Args:
            names (list): 名单列表
        """
        with open(self.names_file, "w", encoding="utf-8") as f:
            for name in names:
                f.write(name + "\n")

    def load_drawn_names(self):
        """加载已抽名单

        Returns:
            list: 已抽名单列表
        """
        if os.path.exists(self.drawn_file):
            try:
                with open(self.drawn_file, "r", encoding="utf-8") as f:
                    data = json.load(f)
                    return data.get("drawn", [])
            except Exception:
                return []
        return []

    def save_drawn_names(self, drawn_names):
        """保存已抽名单

        Args:
            drawn_names (list): 已抽名单列表
        """
        data = {
            "drawn": drawn_names,
            "count": len(drawn_names)
        }
        with open(self.drawn_file, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def append_drawn_name(self, name):
        """追加已抽名单

        Args:
            name (str): 新抽中的名字
        """
        drawn_names = self.load_drawn_names()
        if name not in drawn_names:
            drawn_names.append(name)
            self.save_drawn_names(drawn_names)

    def clear_drawn_names(self):
        """清空已抽名单"""
        self.save_drawn_names([])
