import pandas as pd
def clean(df):
    df = df.copy()
    
    # удаляем, так как очень много пропущенных значений
    cols_to_drop = ['Unnamed: 0', 'condition']
    df = df.drop(columns=[c for c in cols_to_drop if c in df.columns], errors='ignore')
    
    # убираем лишние символы у цены, приводим в числовой вид
    df['price'] = pd.to_numeric(df['price'].astype(str).str.replace(r'[^\d]', '', regex=True), errors='coerce')
    df = df.dropna(subset=['price'])
    
    # ограничиваем выбросы
    limit = df['price'].quantile(0.99)
    df = df[df['price'] <= limit]
    
    # заполняем медианой, приводим в числовой вид
    df['yop'] = pd.to_numeric(df['yop'].astype(str).str.replace(r'[^\d]', '', regex=True), errors='coerce')
    df['yop'] = df['yop'].fillna(df['yop'].median())
    
    # остальные колонки заполняем как 'Unknown', чтобы сохранить записи с частично отсутствующей информацией
    text_cols = df.select_dtypes(include=['object']).columns
    df[text_cols] = df[text_cols].fillna('Unknown')
    
    # убираем дубликаты
    df = df.drop_duplicates()
    
    return df