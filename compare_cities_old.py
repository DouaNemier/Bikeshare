
import pandas as pd
def get_filters():
    """
    Ask user to specify a city, month, and day to analyze.
    Returns:
        (str) city - اسم المدينة
        (str) month - اسم الشهر أو 'all'
        (str) day - اسم اليوم أو 'all'
    """
    # قائمة المدن المقبولة
    cities = ['chicago', 'new york city', 'washington']
    months = ['january','february','march','april','may','june','all']
    days = ['monday','tuesday','wednesday','thursday','friday','saturday','sunday','all']

    # الحصول على المدينة
    city = input("Enter city (Chicago, New York City, Washington): ").lower()
    while city not in cities:
        city = input("Invalid city! Please enter again: ").lower()

    # الحصول على الشهر
    month = input("Enter month (January to June) or 'all': ").lower()
    while month not in months:
        month = input("Invalid month! Please enter again: ").lower()

    # الحصول على اليوم
    day = input("Enter day of week or 'all': ").lower()
    while day not in days:
        day = input("Invalid day! Please enter again: ").lower()

    return city, month, day

# قراءة البيانات لكل مدينة من ملفات CSV الأصلية للمشروع
# تأكدي من المسار الصحيح للملفات csv (عادة تكون موجودة في نفس مجلد المشروع أو مجلد data)

CITY_DATA = {
    'chicago': 'chicago.csv',
    'new york city': 'new_york_city.csv',
    'washington': 'washington.csv'
}

# دالة لتحليل كل مدينة وإرجاع النتائج بشكل منظم
def analyze_city(city, filename, month, day):
    df = pd.read_csv(filename)

    # تحويل وقت البدء لتواريخ لتحليلها
    df['Start Time'] = pd.to_datetime(df['Start Time'])
    df['month'] = df['Start Time'].dt.month
    df['day_of_week'] = df['Start Time'].dt.day_name()
    df['hour'] = df['Start Time'].dt.hour

    # تحليل أساسي
    common_month = df['month'].mode()[0]
    common_day = df['day_of_week'].mode()[0]
    common_hour = df['hour'].mode()[0]
    total_trip_duration = df['Trip Duration'].sum()
    mean_trip_duration = df['Trip Duration'].mean()

    result = {
        'City': city.title(),
        'Most Common Month': common_month,
        'Most Common Day': common_day,
        'Most Common Hour': common_hour,
        'Total Trip Duration (min)': round(total_trip_duration / 60, 2),
        'Average Trip Duration (min)': round(mean_trip_duration / 60, 2),
        'User Types': df['User Type'].value_counts().to_dict()
    }

    if 'Gender' in df.columns:
        result['Gender Count'] = df['Gender'].value_counts().to_dict()
    else:
        result['Gender Count'] = 'N/A'

    if 'Birth Year' in df.columns:
        result['Oldest Year'] = int(df['Birth Year'].min())
        result['Youngest Year'] = int(df['Birth Year'].max())
        result['Most Common Year'] = int(df['Birth Year'].mode()[0])
    else:
        result['Oldest Year'] = result['Youngest Year'] = result['Most Common Year'] = 'N/A'

    return result, df

    
#دالة عرض البيانات الخام
#------------------------------
def display_raw_data(df):
    """تُظهر البيانات الخام 5 صفوف في كل مرة إذا طلب المستخدم ذلك"""
    start = 0
    chunk = 5
    show_data = input("Would you like to see 5 rows of raw data? Enter yes or no: ").strip().lower()

    while show_data == 'yes':
        if start >= len(df):
            print("No more raw data to display.")
            break
        print(df.iloc[start:start + chunk])
        start += chunk
        show_data = input("Would you like to see 5 more rows of data? Enter yes or no: ").strip().lower()


# تطبيق التحليل على كل المدن
#results = []
#for city, filename in CITY_DATA.items():
    #result = analyze_city(city, filename)
   # results.append(result)

# إنشاء DataFrame للمقارنة
#df_results = pd.DataFrame(results)

# عرض النتائج على الشاشة
#print("\n=== مقارنة بين المدن الثلاث ===\n")
#print(df_results)

# حفظها في ملف Excel منظم
#df_results.to_excel('city_comparison.xlsx', index=False)
#print("\n✅ تم حفظ النتائج في ملف city_comparison.xlsx بنجاح!")
city, month, day = get_filters()

# تنفيذ التحليل بناءً على المدينة التي اختارها المستخدم فقط
result , df = analyze_city(city, CITY_DATA[city])

# عرض النتائج على الشاشة
print("\n=== نتائج التحليل لمدينة {} ===\n".format(city.title()))
for key, value in result.items():
    print(f"{key}: {value}")

# حفظ النتائج في ملف Excel
df_result = pd.DataFrame([result])
df_result.to_excel('city_analysis_result.xlsx', index=False)
print("\n✅ تم حفظ النتائج في ملف city_analysis_result.xlsx بنجاح!")
if __name__ == "__main__":
    # يطلب من المستخدم إدخال المدينة والشهر واليوم
    city = input("Enter city (Chicago, New York City, Washington): ").title()
    month = input("Enter month (January to June) or 'all': ").lower()
    day = input("Enter day of week or 'all': ").lower()

    # تحليل المدينة المطلوبة
    result, df = analyze_city(city, city + ".csv", month, day)

    print("\n=== نتائج التحليل لمدينة {} ===\n".format(city))
    for key, value in result.items():
        print(f"{key}: {value}")

    # عرض البيانات الخام للمستخدم
    display_raw_data(df)
print(type(result)) # <class 'dict'>
print(type(df)) # <class 'pandas.core.frame.DataFrame'>
print(result) # يعرض القاموس
print(df.head()) # يعرض أول 5 صفوف من البيانات


