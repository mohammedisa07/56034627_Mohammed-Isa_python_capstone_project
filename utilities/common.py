from configparser import ConfigParser
from pathlib import Path
from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parents[1]

class CommonUtils:
    @staticmethod
    def read_config():
        config = ConfigParser()
        config.read(ROOT / 'config.properties', encoding='utf-8')
        return config['application']

    @staticmethod
    def read_credentials():
        workbook = load_workbook(ROOT / 'testdata' / 'TestData.xlsx', read_only=True)
        try:
            sheet = workbook['Login']
            user_id, password = next(sheet.iter_rows(min_row=2, max_row=2, max_col=2, values_only=True))
            if not user_id or not password:
                raise ValueError('Enter your generated Guru99 credentials in TestData.xlsx (A2 and B2).')
            return str(user_id), str(password)
        finally:
            workbook.close()
