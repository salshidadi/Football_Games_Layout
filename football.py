import arabic_reshaper
from bidi.algorithm import get_display

def fix(text):
    reshaped_text = arabic_reshaper.reshape(text)
    return get_display(reshaped_text)

SaudiLeagueClubsArray = [
    "الهلال",
    "النصر",
    "الأهلي",
    "الاتحاد",
    "الشباب",
    "التعاون",
    "الاتفاق",
    "الفتح",
    "الفيحاء",
    "ضمك",
    "الخليج",
    "الوحدة",
    "النجمة",
    "الأخدود",
    "الرياض",
    "القادسية",
    "الخلود",
    "نيوم"
]

GameStatusArray = [
    "تعادل",
    "انتصار الفريق الأول",
    "انتصار الفريق الثاني",
    "لم يتم إقامة المباراة"
]

StaduimArray = [
    "الفريق الأول",
    "الفريق الثاني"
]

CompetitionArray = [
    "دوري روشن السعودي",
    "كأس السوبر السعودي",
    "كأس الملك",
    "كأس ولي العهد"
]

RefereeArray = [
    "حكم محلي",
    "حكم أجنبي"
]

def SameTeam(Team1, Team2):
    return Team1 == Team2

while True:
    try:
        GameNumber = int(input(fix("أدخل رقم المباراة التي تريد البحث عن تفاصيلها: ")), 0)

        print(bin(GameNumber))

        Team1 = GameNumber & 0b11111
        Team2 = (GameNumber >> 5) & 0b11111
        Satus =  (GameNumber >> 10) & 0b11
        Staduim = (GameNumber >> 12) & 0b1
        Competition = (GameNumber >> 13) & 0b11
        Referee = (GameNumber >> 15) & 0b1

        if(SameTeam(Team1,Team2)):
            print("You entered a number that asks information about a game where the two teams are the same, please enter other number")
            continue

        output = f"المباراة لعبت بين فريقي {SaudiLeagueClubsArray[Team1]} و {SaudiLeagueClubsArray[Team2]} و انتهت المباراة ب {GameStatusArray[Satus]} وأقيمت المباراة على ملعب {StaduimArray[Staduim]} وكانت المباراة ضمن منافسات بطولة {CompetitionArray[Competition]} وأدارها {RefereeArray[Referee]}"
        
        print(fix(output))

    except Exception:
        print("The number you entered is wrong, please try again")
        continue

    Start = input("Do you want to continue search for games? enter y/n: ")
    if Start.upper() == 'N':
        break