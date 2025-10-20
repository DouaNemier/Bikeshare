

"""
Bike Share Analysis Program
Author: Doua Nemier Abed-Alrahman
Purpose: Analyze bike share data for Chicago, New York City, and Washington.
Features:
- Filter by city, month, and day
- Time, trip, station, and user statistics
- Display raw data in chunks
- Save session summaries to Excel
- Handles missing data and invalid inputs
"""


import time
import pandas as pd

# -----------------------------
# City data files
# -----------------------------
CITY_DATA = {
    'chicago': 'chicago.csv',
    'new york city': 'new_york_city.csv',
    'washington': 'washington.csv'
}

OUTPUT_SUMMARY_FILE = "city_analysis_result.xlsx"

# -----------------------------
# Unified input validation
# -----------------------------
def validate_user_input(prompt, valid_options):
    """Validate user input, return a correct value."""
    while True:
        try:
            value = input(prompt).strip().lower()
            if value in valid_options:
                return value
            else:
                print(f"Invalid input. Choose one of: {', '.join(valid_options)}")
        except (KeyboardInterrupt, EOFError):
            print("\nInput interrupted. Exiting program.")
            exit()

# -----------------------------
# Get user filters
# -----------------------------
def get_filters():
    """Ask user for city, month, and day filters."""
    print("\n" + "="*60)
    print("Welcome to the Bike Share Analysis Program".center(60))
    print("="*60)

    city = validate_user_input(
        "Choose a city (Chicago, New York City, Washington): ",
        CITY_DATA.keys()
    )

    months = ['january', 'february', 'march', 'april', 'may', 'june', 'all']
    month = validate_user_input(
        "Choose a month (January to June) or 'all': ", months
    )

    days = ['monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday', 'sunday', 'all']
    day = validate_user_input(
        "Choose a day of the week or 'all': ", days
    )

    return city, month, day

# -----------------------------
# Smart data cleaning
# -----------------------------
def clean_data(df):
    """Clean dataset and handle missing values."""
    if df.empty:
        return df
    if 'Gender' in df.columns:
        df['Gender'] = df['Gender'].fillna('Unknown')
    if 'Birth Year' in df.columns:
        df['Birth Year'] = df['Birth Year'].fillna(0).astype(int)
    if 'Trip Duration' not in df.columns:
        df['Trip Duration'] = 0
    return df

# -----------------------------
# Load and filter data
# -----------------------------
def load_data(city, month, day):
    """Load city data and filter by month and day."""
    try:
        df = pd.read_csv(CITY_DATA[city])
    except FileNotFoundError:
        print(f"Error: File for city '{city}' not found.")
        return pd.DataFrame()
    except Exception as e:
        print(f"Error loading file: {e}")
        return pd.DataFrame()

    if 'Start Time' not in df.columns:
        print("Missing 'Start Time' column.")
        return pd.DataFrame()

    try:
        df['Start Time'] = pd.to_datetime(df['Start Time'])
    except Exception as e:
        print(f"Error converting 'Start Time': {e}")
        return pd.DataFrame()

    df['month'] = df['Start Time'].dt.month
    df['day_of_week'] = df['Start Time'].dt.day_name()
    df['hour'] = df['Start Time'].dt.hour

    if month != 'all':
        months = ['january', 'february', 'march', 'april', 'may', 'june']
        df = df[df['month'] == months.index(month)+1]

    if day != 'all':
        df = df[df['day_of_week'].str.lower() == day]

    df = clean_data(df)

    if df.empty:
        print("No data matching your filters.")
    return df

# -----------------------------
# Time statistics
# -----------------------------
def time_stats(df):
    """Return most common month, day, hour."""
    if df.empty:
        return {'common_month':'N/A','common_day':'N/A','common_hour':'N/A'}
    return {
        'common_month': df['month'].mode()[0],
        'common_day': df['day_of_week'].mode()[0],
        'common_hour': df['hour'].mode()[0]
    }

# -----------------------------
# Trip duration statistics
# -----------------------------
def trip_duration_stats(df):
    """Return total and mean trip duration in seconds."""
    if df.empty:
        return {'total_duration_s':0,'mean_duration_s':0}
    return {
        'total_duration_s': df['Trip Duration'].sum(),
        'mean_duration_s': df['Trip Duration'].mean()
    }

# -----------------------------
# Station statistics
# -----------------------------
def station_stats(df):
    """Return most common start, end stations, and trip."""
    if df.empty:
        return {'common_start':'N/A','common_end':'N/A','common_trip':'N/A'}
    common_start = df['Start Station'].mode()[0] if 'Start Station' in df.columns else 'N/A'
    common_end = df['End Station'].mode()[0] if 'End Station' in df.columns else 'N/A'
    if 'Start Station' in df.columns and 'End Station' in df.columns:
        common_trip = (df['Start Station'] + " → " + df['End Station']).mode()[0]
    else:
        common_trip = 'N/A'
    return {'common_start': common_start,'common_end': common_end,'common_trip': common_trip}

# -----------------------------
# User statistics
# -----------------------------
def user_stats(df):
    """Return counts of user types, gender, and birth years."""
    stats = {}
    if df.empty:
        return {
            'user_types':'N/A',
            'gender_counts':'N/A',
            'earliest_birth':'N/A',
            'most_recent_birth':'N/A',
            'common_birth_year':'N/A'
        }

    stats['user_types'] = df['User Type'].value_counts().to_dict() if 'User Type' in df.columns else 'N/A'
    stats['gender_counts'] = df['Gender'].value_counts().to_dict() if 'Gender' in df.columns else 'N/A'
    if 'Birth Year' in df.columns:
        stats['earliest_birth'] = int(df['Birth Year'].min())
        stats['most_recent_birth'] = int(df['Birth Year'].max())
        stats['common_birth_year'] = int(df['Birth Year'].mode()[0])
    else:
        stats['earliest_birth'] = stats['most_recent_birth'] = stats['common_birth_year'] = 'N/A'
    return stats

# -----------------------------
# Display raw data
# -----------------------------
def display_raw_data(df):
    """Show 5 rows at a time."""
    if df.empty:
        print("No raw data to display.")
        return
    i = 0
    while True:
        show = validate_user_input("Show 5 rows of raw data? (yes/no): ", ['yes','no'])
        if show == 'no':
            break
        print(df.iloc[i:i+5])
        i += 5
        if i >= len(df):
            print("All raw data displayed.")
            break

# -----------------------------
# Save summary
# -----------------------------
def save_summary_to_excel(summary_rows, filename=OUTPUT_SUMMARY_FILE):
    """Save analysis summary to Excel."""
    if not summary_rows:
        print("No summaries to save.")
        return
    df_out = pd.DataFrame(summary_rows)
    df_out.to_excel(filename, index=False)
    print(f"Results saved to {filename}")

# -----------------------------
# Main program
# -----------------------------
def main():
    summary_rows = []
    while True:
        city, month, day = get_filters()
        df = load_data(city, month, day)

        t_stats = time_stats(df)
        d_stats = trip_duration_stats(df)
        s_stats = station_stats(df)
        u_stats = user_stats(df)

        # Display results
        print("\n" + "="*60)
        print("Analysis Summary".center(60))
        print("="*60)
        print(f"City: {city.title()}, Month: {month.title()}, Day: {day.title()}")
        print(f"Most common month: {t_stats['common_month']}")
        print(f"Most common day: {t_stats['common_day']}")
        print(f"Most common hour: {t_stats['common_hour']}")
        print(f"Total trip duration (min): {d_stats['total_duration_s']/60:.2f}")
        print(f"Mean trip duration (min): {d_stats['mean_duration_s']/60:.2f}")
        print(f"Most common start station: {s_stats['common_start']}")
        print(f"Most common end station: {s_stats['common_end']}")
        print(f"Most common trip: {s_stats['common_trip']}")
        print(f"User types counts: {u_stats['user_types']}")
        print(f"Gender counts: {u_stats['gender_counts']}")
        print(f"Earliest birth year: {u_stats['earliest_birth']}")
        print(f"Most recent birth year: {u_stats['most_recent_birth']}")
        print(f"Most common birth year: {u_stats['common_birth_year']}")
        print("="*60)

        # Append to summary
        summary_rows.append({
            "city": city,
            "filter_month": month,
            "filter_day": day,
            "common_month": t_stats['common_month'],
            "common_day": t_stats['common_day'],
            "common_hour": t_stats['common_hour'],
            "total_duration_min": d_stats['total_duration_s']/60,
            "mean_duration_min": d_stats['mean_duration_s']/60,
            "common_start_station": s_stats['common_start'],
            "common_end_station": s_stats['common_end'],
            "common_trip": s_stats['common_trip'],
            "user_types": u_stats['user_types'],
            "gender_counts": u_stats['gender_counts'],
            "earliest_birth": u_stats['earliest_birth'],
            "most_recent_birth": u_stats['most_recent_birth'],
            "common_birth_year": u_stats['common_birth_year'],
            "rows_in_filtered_df": len(df)
        })

        # Show raw data
        display_raw_data(df)

        # Save summary
        save_now = validate_user_input("Save session summary to Excel now? (yes/no): ", ['yes','no'])
        if save_now == 'yes':
            save_summary_to_excel(summary_rows)

        # Restart or exit
        restart = validate_user_input("Restart program for new analysis? (yes/no): ", ['yes','no'])
        if restart == 'no':
            save_all = validate_user_input("Save all summaries before exit? (yes/no): ", ['yes','no'])
            if save_all == 'yes':
                save_summary_to_excel(summary_rows)
            print("Thank you for using the Bike Share Analysis Program!")
            break

if __name__ == "__main__":
    main()
