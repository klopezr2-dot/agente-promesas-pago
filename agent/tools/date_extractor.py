import re
from typing import Optional

def extract_date(text: str) -> Optional[str]:
    patterns = [
        r'(\d{1,2}/\d{1,2}/\d{2,4})',
        r'(\d{1,2}-\d{1,2}-\d{2,4})',
        r'(\d{1,2}\s+de\s+\w+\s+de\s+\d{4})',
    ]

    for pattern in patterns:
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            date_str = match.group(1)
            normalized = normalize_date(date_str)
            if normalized:
                return normalized
    return None

def normalize_date(date_str: str) -> Optional[str]:
    if re.match(r'^\d{1,2}/\d{1,2}/\d{4}$', date_str):
        day, month, year = date_str.split('/')
        return f"{int(day):02d}/{int(month):02d}/{year}"

    if re.match(r'^\d{1,2}-\d{1,2}-\d{4}$', date_str):
        day, month, year = date_str.split('-')
        return f"{int(day):02d}/{int(month):02d}/{year}"

    meses = {
        'enero': '01', 'febrero': '02', 'marzo': '03', 'abril': '04',
        'mayo': '05', 'junio': '06', 'julio': '07', 'agosto': '08',
        'septiembre': '09', 'octubre': '10', 'noviembre': '11', 'diciembre': '12'
    }

    for mes_nombre, mes_num in meses.items():
        if mes_nombre in date_str.lower():
            day_match = re.search(r'(\d{1,2})', date_str)
            year_match = re.search(r'(\d{4})', date_str)
            if day_match and year_match:
                return f"{int(day_match.group(1)):02d}/{mes_num}/{year_match.group(1)}"
    return None