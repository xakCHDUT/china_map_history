"""
省份数据管理类
"""

import json
from pathlib import Path
from typing import Dict, List, Optional


class ProvinceDataManager:
    def __init__(self, data_file: str):
        self.data_file = Path(data_file)
        self.provinces = {}
        self.load_data()

    def load_data(self):
        """从 JSON 文件加载省份数据"""
        try:
            with open(self.data_file, 'r', encoding='utf-8') as f:
                self.provinces = json.load(f)
            print(f"成功加载 {len(self.provinces)} 个省份的数据")
        except FileNotFoundError:
            print(f"错误：找不到数据文件 {self.data_file}")
            self.provinces = []
        except json.JSONDecodeError as e:
            print(f"错误：JSON 解析失败 - {e}")
            self.provinces = []

    def get_province_by_name(self, name: str) -> Optional[Dict]:
        """根据省份名称获取数据"""
        for province in self.provinces:
            if province['name'] == name:
                return province
        return None

    def get_province_by_abbreviation(self, abbreviation: str) -> Optional[Dict]:
        """根据简称获取数据"""
        for province in self.provinces:
            if province['abbreviation'] == abbreviation:
                return province
        return None

    def search_provinces(self, keyword: str) -> List[Dict]:
        """搜索省份（支持名称、简称、历史背景）"""
        keyword = keyword.lower()
        results = []

        for province in self.provinces:
            # 搜索名称
            if keyword in province['name'].lower():
                results.append(province)
                continue

            # 搜索简称
            if keyword in province['abbreviation'].lower():
                results.append(province)
                continue

            # 搜索历史背景
            context = province['abbreviation_origin']['historical_context'].lower()
            if keyword in context:
                results.append(province)
                continue

        return results

    def get_all_provinces(self) -> List[Dict]:
        """获取所有省份"""
        return self.provinces

    def get_regions(self) -> List[str]:
        """获取所有区域列表"""
        regions = set()
        for province in self.provinces:
            if 'region' in province:
                regions.add(province['region'])
        return sorted(list(regions))

    def get_provinces_by_region(self, region: str) -> List[Dict]:
        """根据区域获取省份"""
        results = []
        for province in self.provinces:
            if 'region' in province and province['region'] == region:
                results.append(province)
        return results
