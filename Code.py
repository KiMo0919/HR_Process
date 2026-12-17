
import streamlit as st
from datetime import datetime
from dateutil.relativedelta import relativedelta

def calculate_gratuity(hire_date, end_date, basic_wage, reason='termination'):

    start = datetime.strptime(hire_date, '%Y-%m-%d')
    end = datetime.strptime(end_date, '%Y-%m-%d')

    # التحقق من صحة التواريخ
    if end < start:
        raise ValueError("تاريخ نهاية الخدمة لا يمكن أن يسبق تاريخ التعيين")

    # حساب مدة الخدمة بالسنوات والأشهر والأيام
    duration = relativedelta(end, start)

    years = duration.years
    months = duration.months
    days = duration.days

    # تحويل مدة الخدمة إلى سنوات لأغراض الحساب
    total_years = years + (months / 12) + (days / 365.25)

    # حساب مكافأة نهاية الخدمة
    if total_years <= 5:
        gratuity = (total_years * basic_wage) / 2
    else:
        gratuity = (5 * basic_wage / 2) + ((total_years - 5) * basic_wage)

    # تعديل المكافأة في حالة الاستقالة
    if reason == 'resignation':
        if total_years < 2:
            gratuity = 0
        elif total_years < 5:
            gratuity *= (1 / 3)
        elif total_years < 10:
            gratuity *= (2 / 3)

    return gratuity, years, months, days


# بيانات الموظف
amount, years, months, days = calculate_gratuity(
    '2021-03-16',
    '2026-12-31',
    8050,
    'resignation'
)

# عرض النتائج
st.write("--------------------------------")
st.write("     حساب مكافأة نهاية الخدمة")
st.write("--------------------------------")
st.write(f"مدة الخدمة: {years} سنة و {months} شهر و {days} يوم")
st.write(f"الراتب الأساسي: 8,050 ريال")
st.write(f"مكافأة نهاية الخدمة: {amount:,.2f} ريال")
st.write("--------------------------------")
