# ! واجهة ويب بـ Streamlit لمحاكي الصراف الآلي (ATM) باستخدام Decimal لدقة العمليات المالية
from __future__ import annotations  # تفعيل استخدام أنواع البيانات الحديثة (Type Hints) في تعريف الدوال

from decimal import Decimal, InvalidOperation  # استيراد Decimal للحسابات المالية الدقيقة و InvalidOperation لاصطياد أخطاء تحويل النصوص لأرقام
import streamlit as st  # استيراد مكتبة Streamlit لبناء واجهة الويب التفاعلية

CORRECT_PIN = "1234"  # تحديد الرقم السري الصحيح للتجربة (Demo PIN)
MAX_ATTEMPTS = 3  # تحديد أقصى عدد مسموح به لمحاولات إدخال الرقم السري قبل قفل الجلسة
INITIAL_BALANCE = Decimal("1000.00")  # تحديد الرصيد المبدئي كـ Decimal لمنع أخطاء تقريب الـ float

st.set_page_config(  # ضبط الإعدادات الأساسية لصفحة المتصفح
    page_title="ATM Simulation",  # اسم الصفحة اللي هيظهر في عنوان التاب في المتصفح
    page_icon="🏧",  # الأيقونة (Favicon) اللي هتظهر جنب اسم التاب
    layout="centered",  # توسيط محتوى التطبيق في منتصف الشاشة بشكل مناسب لواجهة ATM
)  # إغلاق دالة إعدادات الصفحة

st.title("🏧 ATM Simulation")  # عرض العنوان الرئيسي الكبير في أعلى الصفحة
st.caption("Built with Python `decimal.Decimal` for exact financial arithmetic (Demo PIN: `1234`)")  # عرض وصف مختصر أسفل العنوان مع توضيح الـ PIN للتجربة

if "attempts" not in st.session_state:  # فحص هل عدّاد المحاولات الخاطئة غير موجود في ذاكرة الجلسة الحالية
    st.session_state.attempts = 0  # تهيئة عدّاد المحاولات الخاطئة عند 0 في أول فتح للصفحة
if "authenticated" not in st.session_state:  # فحص هل حالة تسجيل الدخول غير موجودة في ذاكرة الجلسة
    st.session_state.authenticated = False  # تهيئة حالة الدخول بـ False (المستخدم لسه ما دخلش الـ PIN الصح)
if "locked" not in st.session_state:  # فحص هل حالة قفل الجلسة غير موجودة في ذاكرة الجلسة
    st.session_state.locked = False  # تهيئة حالة القفل بـ False (الجلسة مفتوحة للمحاولة)
if "balance" not in st.session_state:  # فحص هل الرصيد غير موجود في ذاكرة الجلسة
    st.session_state.balance = INITIAL_BALANCE  # تهيئة الرصيد بالقيمة المبدئية 1000.00


def reset_session() -> None:  # دالة مساعدة لإعادة ضبط الجلسة بالكامل وكأن المستخدم فتح التطبيق من جديد
    st.session_state.attempts = 0  # تصفير عدّاد المحاولات الخاطئة
    st.session_state.authenticated = False  # إلغاء حالة تسجيل الدخول
    st.session_state.locked = False  # فك قفل الجلسة
    st.session_state.balance = INITIAL_BALANCE  # إرجاع الرصيد إلى القيمة المبدئية 1000.00


if st.session_state.locked:  # الحالة الأولى: لو الجلسة اتقفلت بسبب استنفاد الـ 3 محاولات
    st.error("Invalid PIN. Maximum attempts exceeded. Session locked.")  # عرض رسالة خطأ حمراء توضح قفل الجلسة
    if st.button("Reset Demo Session", type="primary"):  # عرض زر أساسي لإعادة تشغيل التجربة
        reset_session()  # استدعاء دالة إعادة الضبط عند الضغط على الزر
        st.rerun()  # إعادة تحميل الصفحة فوراً لتظهر شاشة إدخال الـ PIN من جديد

elif not st.session_state.authenticated:  # الحالة الثانية: لو المستخدم لسه ما سجلش دخول والـ Session مش مقفولة
    remaining = MAX_ATTEMPTS - st.session_state.attempts  # حساب عدد المحاولات المتبقية
    st.info(f"Please enter your PIN to continue. Remaining attempts: **{remaining}**")  # عرض شريط معلومات أزرق بالمحاولات المتبقية

    with st.form("pin_form", clear_on_submit=True):  # إنشاء نموذج (Form) لإدخال الـ PIN مع مسح الخانة تلقائياً بعد الإرسال
        pin = st.text_input("Enter PIN", type="password", max_chars=10)  # خانة إدخال نصية مخفية (نقط بدل الأرقام) بحد أقصى 10 حروف
        submitted = st.form_submit_button("Verify PIN", type="primary")  # زر إرسال النموذج للتحقق من الرقم السري

        if submitted:  # لو المستخدم ضغط على زر التحقق
            if pin.strip() == CORRECT_PIN:  # مقارنة الرقم المدخل (بعد إزالة المسافات) بالرقم الصحيح
                st.session_state.authenticated = True  # تغيير حالة المستخدم إلى مسجّل دخول
                st.success("Welcome! PIN verified.")  # عرض رسالة نجاح خضراء
                st.rerun()  # إعادة تشغيل الصفحة فوراً لفتح شاشة عمليات الـ ATM
            else:  # لو الرقم السري غلط
                st.session_state.attempts += 1  # زيادة عدّاد المحاولات الخاطئة بمقدار 1
                if st.session_state.attempts >= MAX_ATTEMPTS:  # التحقق هل وصل للحد الأقصى للمحاولات (3)
                    st.session_state.locked = True  # تفعيل قفل الجلسة
                st.rerun()  # إعادة تشغيل الصفحة لتحديث عدد المحاولات المتبقية أو إظهار شاشة القفل

else:  # الحالة الثالثة: المستخدم أدخل الـ PIN الصح ودخل شاشة الـ ATM
    st.metric(label="Current Balance", value=f"{st.session_state.balance:.2f}")  # عرض الرصيد الحالي في كارت رقمي بارز بمنزلتين عشريتين
    st.divider()  # رسم خط فاصل أفقي أنيق

    tab_balance, tab_deposit, tab_withdraw = st.tabs(  # تقسيم العمليات إلى 3 تبويبات واضحة
        ["💰 Balance", "➕ Deposit", "➖ Withdraw"]  # أسماء التبويبات مع الأيقونات
    )  # إغلاق تعريف التبويبات

    with tab_balance:  # محتوى تبويب الاستعلام عن الرصيد
        st.subheader("Current Balance Check")  # عنوان فرعي للتبويب
        st.success(f"Balance: **{st.session_state.balance:.2f}**")  # عرض الرصيد الحالي داخل مربع أخضر
        st.caption("THANK YOU FOR USING OUR ATM")  # رسالة شكر للمستخدم

    with tab_deposit:  # محتوى تبويب الإيداع
        st.subheader("Deposit Operation")  # عنوان فرعي لتبويب الإيداع
        with st.form("deposit_form", clear_on_submit=True):  # إنشاء نموذج للإيداع مع مسح الخانة بعد كل عملية
            raw_deposit = st.text_input("Amount", placeholder="e.g., 250.50")  # خانة إدخال مبلغ الإيداع كنص لتحويله لـ Decimal بأمان
            dep_submitted = st.form_submit_button("Deposit", type="primary")  # زر تنفيذ عملية الإيداع

            if dep_submitted:  # لو المستخدم ضغط على زر Deposit
                try:  # محاولة تحويل النص المدخل إلى رقم عشري دقيق Decimal
                    amount = Decimal(raw_deposit.strip())  # إزالة المسافات وتحويل النص لـ Decimal
                except InvalidOperation:  # لو المستخدم كتب حروف أو رموز مش رقمية
                    st.error("Invalid input. Please enter a numeric amount.")  # عرض رسالة خطأ واضحة
                else:  # لو التحويل لـ Decimal نجح بدون أخطاء
                    if not amount.is_finite() or amount <= Decimal("0"):  # رفض القيم غير المنتهية (NaN/Inf) أو الصفر أو السالب
                        st.error("Invalid amount. Amount must be greater than zero.")  # عرض رسالة خطأ توضح إن المبلغ لازم يكون موجب
                    else:  # لو المبلغ سليم وموجب
                        st.session_state.balance += amount  # إضافة المبلغ إلى الرصيد المحفوظ في الجلسة
                        st.success(  # عرض رسالة نجاح خضراء بالعملية
                            f"Deposited: {amount:.2f} | New balance: {st.session_state.balance:.2f}"  # طباعة المبلغ المودع والرصيد الجديد بمنزلتين عشريتين
                        )  # إغلاق رسالة النجاح
                        st.caption("ALL DONE — THANK YOU FOR USING OUR ATM")  # رسالة ختامية بعد إتمام الإيداع

    with tab_withdraw:  # محتوى تبويب السحب
        st.subheader("Withdraw Operation")  # عنوان فرعي لتبويب السحب
        with st.form("withdraw_form", clear_on_submit=True):  # إنشاء نموذج للسحب مع مسح الخانة بعد كل عملية
            raw_withdraw = st.text_input("Amount", placeholder="e.g., 100.00")  # خانة إدخال مبلغ السحب كنص لتحويله لـ Decimal بأمان
            wd_submitted = st.form_submit_button("Withdraw", type="primary")  # زر تنفيذ عملية السحب

            if wd_submitted:  # لو المستخدم ضغط على زر Withdraw
                try:  # محاولة تحويل النص المدخل إلى رقم عشري دقيق Decimal
                    amount = Decimal(raw_withdraw.strip())  # إزالة المسافات وتحويل النص لـ Decimal
                except InvalidOperation:  # لو المستخدم كتب حروف أو رموز مش رقمية
                    st.error("Invalid input. Please enter a numeric amount.")  # عرض رسالة خطأ واضحة
                else:  # لو التحويل لـ Decimal نجح بدون أخطاء
                    if not amount.is_finite() or amount <= Decimal("0"):  # رفض القيم غير المنتهية أو الصفر أو السالب
                        st.error("Invalid amount. Amount must be greater than zero.")  # عرض رسالة خطأ توضح إن المبلغ لازم يكون موجب
                    elif amount > st.session_state.balance:  # فحص لو المبلغ المطلوب سحبه أكبر من الرصيد المتاح
                        st.error("Insufficient funds.")  # عرض رسالة عدم كفاية الرصيد
                    else:  # لو المبلغ سليم وأقل من أو يساوي الرصيد
                        st.session_state.balance -= amount  # خصم المبلغ من الرصيد المحفوظ في الجلسة
                        st.success(  # عرض رسالة نجاح خضراء بالعملية
                            f"Withdrew: {amount:.2f} | Remaining balance: {st.session_state.balance:.2f}"  # طباعة المبلغ المسحوب والرصيد المتبقي بمنزلتين عشريتين
                        )  # إغلاق رسالة النجاح
                        st.caption("ALL DONE — THANK YOU FOR USING OUR ATM")  # رسالة ختامية بعد إتمام السحب

    st.divider()  # رسم خط فاصل أفقي قبل زر الخروج
    if st.button("Exit / End Session"):  # عرض زر إنهاء الجلسة
        reset_session()  # إعادة ضبط الجلسة بالكامل وتصفير الرصيد والمحاولات
        st.info("Session termination. Goodbye!")  # عرض رسالة وداع وإنهاء الجلسة
        st.rerun()  # إعادة تحميل الصفحة فوراً للرجوع إلى شاشة الـ PIN