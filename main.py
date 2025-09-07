import pandas as pd

#series
data = [10, 20, 30, 40]
s = pd.Series(data, index=['a', 'b', 'c', 'd'])
print(s)
print("عنصر با ایندکس b:", s['b'])

#Dataframes
data = {
    'نام': ['علی', 'رضا', 'مریم', 'سارا'],
    'سن': [23, 25, 22, 24],
    'نمره': [18, 19, 17, 20]
}

df = pd.DataFrame(data)
print(df)

# انتخاب یک ستون
print(df['نام'])

# انتخاب چند ستون
print(df[['نام', 'نمره']])

# انتخاب سطر خاص (با loc یا iloc)
print(df.loc[0])     # سطر اول بر اساس لیبل
print(df.iloc[1])    # سطر دوم بر اساس ایندکس


#read from excel/csv
df = pd.read_csv("data.csv")
print(df.head())   # نمایش ۵ سطر اول


#important functions
print(df.describe())   # آمار کلی (میانگین، میانه، ...)
print(df.info())       # اطلاعات ستون‌ها
print(df['سن'].mean()) # میانگین ستون سن
print(df.sort_values(by='نمره', ascending=False))  # مرتب‌سازی
