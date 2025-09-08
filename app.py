from flask import Flask, jsonify, render_template
import re

app = Flask(__name__)

OCR_TEXT = """
1 Abdi Kumera Tesso 13,500.00 13,500.00 0.0%
2 Abdi Yaikob Mulatu 174,400.00 174,400.00 0.0%
3 Abeba Haile Eshetu 27,000.00 27,000.00 0.0%
4 Abiy Abebe Tefera 41,000.00 41,000.00 0.0%
5 Abiy Tibebu Adenew 245,652.17 245,652.17 0.0%
6 Abraham Aregawi G/Hiwot 87,010.00 87,010.00 0.0%
7 Adisu Gonder Berenda 68,000.00 68,000.00 0.0%
8 Adisu Mamo Ayana 15,750.00 15,750.00 0.0%
9 Alemayew Yonas Hordofa 1,089,177.08 1,089,177.08 0.0%
10 Amdee Altaye Zike 12,589,500.00 12,589,500.00 0.0%
11 Amerti Gemechu Dinagde 2,034,534.86 2,034,534.86 0.0%
12 Amir Sultan Bedewi 27,000.00 27,000.00 0.0%
13 Ashebir Abera Abebe 109,060.01 109,060.01 0.0%
14 Ayana Alemu Tesema 10,500.00 10,500.00 0.0%
15 Ayansa Kebede Kitila 68,800.00 68,800.00 0.0%
16 Ayantu Kefale Marine 584,022.04 584,022.04 0.0%
17 Bacha Adamu Etefa 2,434,230.36 2,434,230.36 0.0%
18 Bethlehem Fufa Urgessa 19,374,836.59 19,374,836.59 0.0%
19 Bikila Kumera Tolasa 21,248.44 21,248.44 0.0%
20 Biruk Worku Challa 88,053.00 88,053.00 0.0%
21 Chala Fite Bucho 2,918,507.41 2,918,507.41 0.0%
22 Daniel Bulti Gelan 155,690.98 155,690.98 0.0%
23 Deme Buli Feyissa 124,805.46 124,805.46 0.0%
24 Derartu Kebede Belay 451,129.73 451,129.73 0.0%
25 Dereje Degefu Ayana 85,757,163.53 85,757,163.53 0.0%
26 Enaniye Woretaw Tafese 50,907,075.24 50,907,075.24 0.0%
27 Endalew Temesgen Werknh 9,671.20 9,671.20 0.0%
28 Ephrem Nigus Bishaw 4,417,372.23 4,417,372.23 0.0%
29 Eyoha Gadisa Zeleke 3,714,668.89 3,714,668.89 0.0%
30 Fassil Bayansegn Assefa 10,500.00 10,500.00 0.0%
31 Fetiha Seyoum Kidane 10,500.00 10,500.00 0.0%
32 Fraol Wase Alemu 30,000.00 30,000.00 0.0%
33 Gadisa Kelbesa Regasa 40,000.00 40,000.00 0.0%
34 Gemechu Turi Gurare 29,000.00 29,000.00 0.0%
35 Getachew Shiferaw Negeri 438,001.40 438,001.40 0.0%
36 Gidyelem Shibu Kelecha 51,400.00 51,400.00 0.0%
37 Hiwot Ayal Abera 5,415,248.92 5,415,248.92 0.0%
38 Idosa Aguma Wakene 4,500.00 4,500.00 0.0%
39 Jaleta Ayana Daka 1,600.00 1,600.00 0.0%
40 Jemal Tariku Tesso 12,500.00 12,500.00 0.0%
"""

def parse_data(text):
    lines = text.strip().split('\n')
    data = []
    for line in lines:
        # Correcting regex to handle names with spaces and potential missing values
        match = re.match(r'^\d+\s+([\w\s/]+?)\s+([\d,]+\.\d{2})\s+([\d,]+\.\d{2})\s+([\d.]+%?)$', line.strip())
        if not match:
            # Fallback for lines that might be structured slightly differently
            parts = re.split(r'\s{2,}', line.strip()) # Split by 2 or more spaces
            if len(parts) >= 4:
                try:
                    name = ' '.join(parts[0].split()[1:])
                    total_amount = float(parts[1].replace(',', ''))
                    settled_amount = float(parts[2].replace(',', ''))
                    unsettled_amount = total_amount - settled_amount # Assuming unsettled is calculated
                    data.append({
                        'PurchaserName': name,
                        'TotalAmount': total_amount,
                        'SettledAmount': settled_amount,
                        'UnsettledAmt': unsettled_amount
                    })
                except (ValueError, IndexError):
                    continue # Skip lines that can't be parsed
            continue

        purchaser_name = match.group(1).strip()
        total_amount = float(match.group(2).replace(',', ''))
        settled_amount = float(match.group(3).replace(',', ''))
        unsettled_amount = total_amount - settled_amount

        data.append({
            'PurchaserName': purchaser_name,
            'TotalAmount': total_amount,
            'SettledAmount': settled_amount,
            'UnsettledAmt': unsettled_amount
        })
    return data

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/data')
def get_data():
    data = parse_data(OCR_TEXT)
    return jsonify(data)

if __name__ == '__main__':
    app.run(debug=True)
