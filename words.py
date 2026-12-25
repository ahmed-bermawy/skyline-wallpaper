"""Everything the wallpaper says, in each language; the terminal always speaks English. To add a language, add a Language below."""
import os

from PIL import features

EASTERN = str.maketrans("0123456789", "٠١٢٣٤٥٦٧٨٩")

class Language:
    """English, and the pattern for the others."""
    code, name, rtl, comma = "en", "English", False, ","
    prayers = {"fajr": "Fajr", "sunrise": "Sunrise", "dhuhr": "Dhuhr", "asr": "Asr", "maghrib": "Maghrib", "isha": "Isha"}
    months = ("Muharram", "Safar", "Rabi I", "Rabi II", "Jumada I", "Jumada II",
              "Rajab", "Shaban", "Ramadan", "Shawwal", "Dhu al-Qadah", "Dhu al-Hijjah")
    eid = "Eid Mubarak"

    def time(self, t): return t.strftime("%I:%M %p").lstrip("0")
    def left(self, minutes): return f"in {minutes // 60}h {minutes % 60:02d}m" if minutes >= 60 else f"in {minutes} min"
    def date(self, day, month, year): return f"{day} {self.months[month - 1]} {year}"
    def weather(self, wx): return wx.label if wx.temp is None else f"{round(wx.temp)}° {wx.label}"

class Arabic(Language):
    code, name, rtl, comma = "ar", "Arabic", True, "،"
    prayers = {"fajr": "الفجر", "sunrise": "الشروق", "dhuhr": "الظهر", "asr": "العصر", "maghrib": "المغرب", "isha": "العشاء"}
    months = ("محرم", "صفر", "ربيع الأول", "ربيع الآخر", "جمادى الأولى", "جمادى الآخرة",
              "رجب", "شعبان", "رمضان", "شوال", "ذو القعدة", "ذو الحجة")
    eid = "عيد مبارك"
    sky = {"Clear": "صافٍ", "Mostly clear": "صافٍ غالبًا", "Partly cloudy": "غائم جزئيًا", "Cloudy": "غائم", "Fog": "ضباب",
           "Light rain": "مطر خفيف", "Rain": "مطر", "Heavy rain": "مطر غزير", "Thunderstorm": "عاصفة رعدية",
           "Light snow": "ثلج خفيف", "Snow": "ثلج", "Heavy snow": "ثلج كثيف",
           "Light sleet": "مطر ثلجي خفيف", "Sleet": "مطر ثلجي", "Heavy sleet": "مطر ثلجي غزير"}

    def number(self, n): return str(n).translate(EASTERN)
    def time(self, t): return self.number(f"{t.hour % 12 or 12}:{t.minute:02d}") + (" ص" if t.hour < 12 else " م")
    def left(self, minutes):
        return "باقي " + self.number(f"{minutes // 60}:{minutes % 60:02d}" if minutes >= 60 else f"{minutes} د")
    def date(self, day, month, year): return f"{self.number(day)} {self.months[month - 1]} {self.number(year)} هـ"
    def weather(self, wx):
        label = self.sky.get(wx.label, wx.label)
        if wx.temp is None: return label
        t = round(wx.temp)                              # in words: Arabic fonts often have no degree sign
        return f"{label}، {self.number(abs(t))} " + ("تحت الصفر" if t < 0 else "درجة")

LANGUAGES = {c.code: c() for c in (Language, Arabic)}

def can_draw(code):
    """Joining Arabic letters needs Pillow with the Raqm library, which the distributions include."""
    return not LANGUAGES[code].rtl or features.check("raqm")

def system_language():
    """The desktop's language, if the wallpaper speaks it."""
    code = (os.environ.get("LC_ALL") or os.environ.get("LC_MESSAGES") or os.environ.get("LANG") or "")[:2]
    return code if code in LANGUAGES and can_draw(code) else "en"
