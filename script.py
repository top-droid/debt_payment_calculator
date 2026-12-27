from dateutil.relativedelta import *
from datetime import datetime
from currencies import Currency
import numbr


# dictionary storing the currency codes as keys, and the currency codes as well as the full name as values.
currencies = {
    "AED": ["AED", "UNITED ARAB EMIRATES DIRHAM"],
    "AFN": ["AFN", "AFGHAN AFGHANI"],
    "ALL": ["ALL", "ALBANIAN LEK"],
    "AMD": ["AMD", "ARMENIAN DRAM"],
    "ANG": ["ANG", "NETHERLANDS ANTILLEAN GUILDER"],
    "AOA": ["AOA", "ANGOLAN KWANZA"],
    "ARS": ["ARS", "ARGENTINE PESO"],
    "AUD": ["AUD", "AUSTRALIAN DOLLAR"],
    "AWG": ["AWG", "ARUBAN FLORIN"],
    "AZN": ["AZN", "AZERBAIJANI MANAT"],
    "BAM": ["BAM", "BOSNIA AND HERZEGOVINA CONVERTIBLE MARK"],
    "BBD": ["BBD", "BARBADIAN DOLLAR"],
    "BDT": ["BDT", "BANGLADESHI TAKA"],
    "BGN": ["BGN", "BULGARIAN LEV"],
    "BHD": ["BHD", "BAHRAINI DINAR"],
    "BND": ["BND", "BRUNEI DOLLAR"],
    "BOB": ["BOB", "BOLIVIAN BOLIVIANO"],
    "BRL": ["BRL", "BRAZILIAN REAL"],
    "BSD": ["BSD", "BAHAMIAN DOLLAR"],
    "BTN": ["BTN", "BHUTANESE NGULTRUM"],
    "BWP": ["BWP", "BOTSWANA PULA"],
    "BZD": ["BZD", "BELIZE DOLLAR"],
    "CAD": ["CAD", "CANADIAN DOLLAR"],
    "CHF": ["CHF", "SWISS FRANC"],
    "CLP": ["CLP", "CHILEAN PESO"],
    "CNY": ["CNY", "CHINESE YUAN"],
    "COP": ["COP", "COLOMBIAN PESO"],
    "CRC": ["CRC", "COSTA RICAN COLON"],
    "CZK": ["CZK", "CZECH KORUNA"],
    "DKK": ["DKK", "DANISH KRONE"],
    "DOP": ["DOP", "DOMINICAN PESO"],
    "DZD": ["DZD", "ALGERIAN DINAR"],
    "EGP": ["EGP", "EGYPTIAN POUND"],
    "ETB": ["ETB", "ETHIOPIAN BIRR"],
    "EUR": ["EUR", "EURO"],
    "FJD": ["FJD", "FIJIAN DOLLAR"],
    "GBP": ["GBP", "BRITISH POUND STERLING"],
    "GEL": ["GEL", "GEORGIAN LARI"],
    "GHS": ["GHS", "GHANAIAN CEDI"],
    "GMD": ["GMD", "GAMBIAN DALASI"],
    "GTQ": ["GTQ", "GUATEMALAN QUETZAL"],
    "GYD": ["GYD", "GUYANESE DOLLAR"],
    "HKD": ["HKD", "HONG KONG DOLLAR"],
    "HNL": ["HNL", "HONDURAN LEMPIRA"],
    "HUF": ["HUF", "HUNGARIAN FORINT"],
    "IDR": ["IDR", "INDONESIAN RUPIAH"],
    "ILS": ["ILS", "ISRAELI NEW SHEKEL"],
    "INR": ["INR", "INDIAN RUPEE"],
    "ISK": ["ISK", "ICELANDIC KRONA"],
    "JEP": ["JEP", "JERSEY POUND"],
    "JMD": ["JMD", "JAMAICAN DOLLAR"],
    "JOD": ["JOD", "JORDANIAN DINAR"],
    "JPY": ["JPY", "JAPANESE YEN"],
    "KES": ["KES", "KENYAN SHILLING"],
    "KGS": ["KGS", "KYRGYZSTANI SOM"],
    "KHR": ["KHR", "CAMBODIAN RIEL"],
    "KRW": ["KRW", "SOUTH KOREAN WON"],
    "KWD": ["KWD", "KUWAITI DINAR"],
    "KYD": ["KYD", "CAYMAN ISLANDS DOLLAR"],
    "KZT": ["KZT", "KAZAKHSTANI TENGE"],
    "LBP": ["LBP", "LEBANESE POUND"],
    "LKR": ["LKR", "SRI LANKAN RUPEE"],
    "MAD": ["MAD", "MOROCCAN DIRHAM"],
    "MDL": ["MDL", "MOLDOVAN LEU"],
    "MGA": ["MGA", "MALAGASY ARIARY"],
    "MKD": ["MKD", "MACEDONIAN DENAR"],
    "MMK": ["MMK", "MYANMAR KYAT"],
    "MNT": ["MNT", "MONGOLIAN TUGRIK"],
    "MOP": ["MOP", "MACANESE PATACA"],
    "MUR": ["MUR", "MAURITIAN RUPEE"],
    "MVR": ["MVR", "MALDIVIAN RUFIYAA"],
    "MXN": ["MXN", "MEXICAN PESO"],
    "MYR": ["MYR", "MALAYSIAN RINGGIT"],
    "MZN": ["MZN", "MOZAMBICAN METICAL"],
    "NAD": ["NAD", "NAMIBIAN DOLLAR"],
    "NGN": ["NGN", "NIGERIAN NAIRA"],
    "NIO": ["NIO", "NICARAGUAN CORDOBA"],
    "NOK": ["NOK", "NORWEGIAN KRONE"],
    "NPR": ["NPR", "NEPALESE RUPEE"],
    "NZD": ["NZD", "NEW ZEALAND DOLLAR"],
    "OMR": ["OMR", "OMANI RIAL"],
    "PEN": ["PEN", "PERUVIAN SOL"],
    "PGK": ["PGK", "PAPUA NEW GUINEAN KINA"],
    "PHP": ["PHP", "PHILIPPINE PESO"],
    "PKR": ["PKR", "PAKISTANI RUPEE"],
    "PLN": ["PLN", "POLISH ZLOTY"],
    "PYG": ["PYG", "PARAGUAYAN GUARANI"],
    "QAR": ["QAR", "QATARI RIAL"],
    "RON": ["RON", "ROMANIAN LEU"],
    "RSD": ["RSD", "SERBIAN DINAR"],
    "RUB": ["RUB", "RUSSIAN RUBLE"],
    "RWF": ["RWF", "RWANDAN FRANC"],
    "SAR": ["SAR", "SAUDI RIYAL"],
    "SCR": ["SCR", "SEYCHELLOIS RUPEE"],
    "SEK": ["SEK", "SWEDISH KRONA"],
    "SGD": ["SGD", "SINGAPORE DOLLAR"],
    "SYP": ["SYP", "SYRIAN POUND"],
    "THB": ["THB", "THAI BAHT"],
    "TND": ["TND", "TUNISIAN DINAR"],
    "TRY": ["TRY", "TURKISH LIRA"],
    "TTD": ["TTD", "TRINIDAD AND TOBAGO DOLLAR"],
    "TWD": ["TWD", "NEW TAIWAN DOLLAR"],
    "TZS": ["TZS", "TANZANIAN SHILLING"],
    "UAH": ["UAH", "UKRAINIAN HRYVNIA"],
    "UGX": ["UGX", "UGANDAN SHILLING"],
    "USD": ["USD", "UNITED STATES DOLLAR"],
    "UYU": ["UYU", "URUGUAYAN PESO"],
    "VND": ["VND", "VIETNAMESE DONG"],
    "VUV": ["VUV", "VANUATU VATU"],
    "WST": ["WST", "SAMOAN TALA"],
    "XAF": ["XAF", "CENTRAL AFRICAN CFA FRANC"],
    "XBT": ["XBT", "BITCOIN"],
    "XCD": ["XCD", "EAST CARIBBEAN DOLLAR"],
    "XOF": ["XOF", "WEST AFRICAN CFA FRANC"],
    "XPF": ["XPF", "CFP FRANC"],
    "ZAR": ["ZAR", "SOUTH AFRICAN RAND"],
    "ZMW": ["ZMW", "ZAMBIAN KWACHA"]
}

# function that will ask the user what currency are they using, and it will run until the program receives a valid currency.
def get_currency():
    while True:
        selected_currency = input('What currency are you using? ').strip().upper()
        if any(selected_currency in val for val in currencies.values()): 
            # iterate thorugh currency dictionary
            for currency_code in currencies:
                # if the currency written by the user is found, print the currency and return its currecy code(ex: USD)
                if selected_currency in currencies[currency_code]:
                    print(f'You are using {currencies[currency_code][1]}')
                    return currencies[currency_code][0]
                else:
                    pass
        else:
            print('Please type a valid currency')   

# set up the currency variable to be able to use the currency module
currency = Currency(get_currency())


# function that will ask the user for his/her income and expenses excluding the debt payment
def get_income_and_expenses():
    while True:
        try:
            income = int(input("What's your income? "))
        except ValueError:
            print("Please enter a whole number.")
        else:
            break

    while True:
        try:
            expenses = int(input("How high are your expenses, excluding debt payments? "))
        except ValueError:
                print("Please enter a whole number.")
        else:
            break
    return income, expenses

income, expenses = get_income_and_expenses()

discretionary_income = income - expenses
if discretionary_income <= 0:
    print("You don't have enough money to pay your debt off. You have to either increase your income or lower your expenses.")
    if discretionary_income < 0:
        print(f"At the end of the month, you are left with a negative balance of {currency.get_money_format(abs(discretionary_income))}.")
    elif discretionary_income == 0:
        print(f"At the end of the month, you are left with a balance of {currency.get_money_format(discretionary_income)}.")
    quit()

quit()

creditors_info = {}
number_of_creditors = int(input("How many different creditors do you have? "))
for i in range(1, number_of_creditors + 1):
    ordinal_number = numbr.Cast(i, target = "Ordinal Number")
    name_of_creditor = input(f"What is the name of the {ordinal_number} creditor? ")
    monthly_repayment_amount = input(f"How much is your monthly repayment towards {name_of_creditor}? ")
    total_credit_amount = input("How much is required to pay this credit off completely? ")
    # Add a Dictionary item with the following format: 
    # Name of creditor: Monthly repayment amount, total credit amount, 0(Paid months starting from now)
    creditors_info[name_of_creditor] = [int(monthly_repayment_amount), int(total_credit_amount), 0]
print(f"Information about the creditors: {creditors_info}\n")

# Check if the use has enough disposable income to pay each creditor
total_monthly_credit_payment = 0
for creditor in creditors_info:
    total_monthly_credit_payment += creditors_info.get(i)[0]
if discretionary_income >= total_monthly_credit_payment:
    pass
elif discretionary_income < total_monthly_credit_payment:
    money_needed = abs(discretionary_income - total_monthly_credit_payment)
    print(f"You don't have enough discretionary income, for the credit repayments.")
    print(f"You need {money_needed} more per month, to be able to pay all of your creditors.")



# Calculate how many months it will take to settle each credit
for i in creditors_info:
    month_count = 0
    while creditors_info.get(i)[1] > 0:
        creditors_info.get(i)[1] = (creditors_info.get(i)[1] - creditors_info.get(i)[0])
        month_count += 1
    creditors_info.get(i)[2] = month_count

for i in creditors_info:
    print(f"The debt towards {i}, will be settled in {creditors_info.get(i)[2]} months!\n")

# Algorithm that finds the credit that will be fully paid last and how many months it will take.
last_settled_credit_duration = 0
last_settled_credit_name = []
for creditor in creditors_info:
    if creditors_info.get(creditor)[2] > last_settled_credit_duration:
        last_settled_credit_duration = creditors_info.get(creditor)[2]
        last_settled_credit_name.clear()
        last_settled_credit_name.append(creditor)
    elif creditors_info.get(creditor)[2] == last_settled_credit_duration:
        last_settled_credit_name.append(creditor)
    else:
        pass


if len(last_settled_credit_name) == 1:
    print(f"The credit towards {last_settled_credit_name} will be the last one the get settled")
    print(f"It will take {last_settled_credit_duration} months to be fully paid off")
    print()
elif len(last_settled_credit_name) >= 2:
    result = ""
    for creditor in range(0, len(last_settled_credit_name) - 1):
        result += last_settled_credit_name[creditor] + ", "
    result += "and " + last_settled_credit_name[-1]
    print(f"The credits towards {result} will be the last ones to get settled.")
    print(f"It will take {last_settled_credit_duration} months for them, to be fully paid off")
    
current_date = datetime.now()
final_settlement_date = current_date + relativedelta(months =+ last_settled_credit_duration)

print(f"Your final credit will be paid off in {final_settlement_date.strftime("%B")} {final_settlement_date.strftime("%Y")}")
print(f"That's {last_settled_credit_duration} months from now.")




# def main():
#     ...

if __name__ == '__main__':
    main() 