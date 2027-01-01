"""この台帳だけの設定。ほかのスクリプトは姉妹の台帳と共通。"""
OVERVIEW = "overview/memory_dip_series_ic_overview.json"
SOURCES = "datasheets/memory_dip_sources.json"
STATUS = "datasheets/memory_dip_series_ic_datasheet_collection_status.json"
RELATED = "overview/related_ledgers.json"
EXCEPTIONS = "overview/exception_candidates.json"
INDEX_TITLE = "記憶器 DIP IC 一覧"
CATEGORIES = {
    "01_sram": "SRAM",
    "02_parallel_eeprom": "並列 EEPROM（28C 系）",
    "03_eprom_otp": "EPROM・OTP（27C 系）",
    "04_parallel_flash": "並列 Flash（29F 系）",
    "05_serial_eeprom": "シリアル EEPROM（24C 系）",
    "06_serial_flash_eeprom": "シリアル Flash・EEPROM（25 系）",
    "07_dram": "DRAM",
    "08_nvram": "NVRAM（将来の枠）",
    "09_fram": "FRAM（将来の枠）",
}
