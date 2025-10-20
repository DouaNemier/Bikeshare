
import time
import pandas as pd

# بيانات ملفات المدن
CITY_DATA = {
    'chicago': 'chicago.csv',
    'new york city': 'new_york_city.csv',
    'washington': 'washington.csv'
}

def get_filters():
    """
    يطلب من المستخدم اختيار المدينة والشهر واليوم لتحليل البيانات.
    يضمن صحة الإدخال ويحولها إلى صيغة مناسبة.
    Returns:
        (str) city - اسم المدينة
        (str) month - اسم الشهر أو 'all'
        (str) day - اسم اليوم أو 'all'
    """
    print('مرحبًا بك في برنامج تحليل بيانات Bike Share!')

    # اختيار المدينة
    while True:
        city = input("اختر مدينة (Chicago, New York City, Washington): ").lower()
        if city in CITY_DATA:
            break
        else:
            print("الرجاء إدخال اسم مدينة صحيح.")

    # اختيار الشهر
    months = ['january', 'february', 'march', 'april', 'may', 'june', 'all']
    while True:
        month = input("اختر شهرًا (January to June) أو all لجميع الأشهر: ").lower()
        if month in months:
            break
        else:
            print("الرجاء إدخال شهر صحيح.")

    # اختيار يوم الأسبوع
    days = ['monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday', 'sunday', 'all']
    while True:
        day = input("اختر يوم الأسبوع أو all لجميع الأيام: ").lower()
        if day in days:
            break
        else:
            print("الرجاء إدخال يوم صحيح.")

    print('-'*40)
    return city, month, day

def load_data(city, month, day):
    """
    تحميل بيانات المدينة المحددة ومعالجتها حسب الشهر واليوم.
    Args:
        city, month, day (str)
    Returns:
        df (DataFrame) - بيانات المدينة مصفاة حسب الاختيارات
    """
    df = pd.read_csv(CITY_DATA[city])
    df['Start Time'] = pd.to_datetime(df['Start Time'])
    
    df['month'] = df['Start Time'].dt.month
    df['day_of_week'] = df['Start Time'].dt.day_name()
    df['hour'] = df['Start Time'].dt.hour

    if month != 'all':
        months = ['january', 'february', 'march', 'april', 'may', 'june']
        month_index = months.index(month) + 1
        df = df[df['month'] == month_index]

    if day != 'all':
        df = df[df['day_of_week'].str.lower() == day]

    return df

def time_stats(df):
    """عرض إحصاءات الوقت الأكثر شيوعًا"""
    print('\nإحصاءات الوقت الأكثر شيوعًا...\n')
    common_month = df['month'].mode()[0]
    common_day = df['day_of_week'].mode()[0]
    common_hour = df['hour'].mode()[0]

    print(f"الشهر الأكثر شيوعًا: {common_month}")
    print(f"اليوم الأكثر شيوعًا: {common_day}")
    print(f"الساعة الأكثر شيوعًا: {common_hour}")

def trip_duration_stats(df):
    """عرض إحصاءات مدة الرحلات"""
    print('\nإحصاءات مدة الرحلات...\n')
    total_duration = df['Trip Duration'].sum()
    mean_duration = df['Trip Duration'].mean()

    print(f"إجمالي مدة الرحلات (بالدقائق): {total_duration/60:.2f}")
    print(f"متوسط مدة الرحلات (بالدقائق): {mean_duration/60:.2f}")

def raw_data(df):
    """عرض 5 صفوف من البيانات الخام عند الطلب"""
    i = 0
    while True:
        show = input("هل تريد عرض 5 صفوف من البيانات الخام؟ (yes/no): ").lower()
        if show != 'yes':
            break
        print(df.iloc[i:i+5])
        i += 5
        if i >= len(df):
            print("تم عرض كل البيانات.")
            break

def main():
    while True:
        city, month, day = get_filters()
        df = load_data(city, month, day)
        
        time_stats(df)
        trip_duration_stats(df)
        raw_data(df)
        
        restart = input('\nهل تريد إعادة تشغيل البرنامج؟ (yes/no): ').lower()
        if restart != 'yes':
            print("شكرًا لاستخدامك البرنامج!")
            break

if __name__ == "__main__":
    main()