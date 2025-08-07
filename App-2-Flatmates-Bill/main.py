import webbrowser, os

from fpdf import FPDF

class Bill:
    """
    Object that contains data about a bill, such as
    total amount and period of the bill.
    """

    def __init__(self, amount, period):
        self.amount = amount
        self.period = period


class Flatmate:
    """
    Create a flatemate person who lives in the flat
    and pays a share of the bill.
    """
    
    def __init__(self, name, days_in_house):
        self.name = name
        self.days_in_house = days_in_house

    def pays(self, bill, flatmate2):
        weight = self.days_in_house / (self.days_in_house + marry.days_in_house)
        to_pay = weight * bill.amount
        return to_pay


class PdfReport:
    """
    Create a Pdf file that contains data about the
    flatmates such as their name, thair due amounts
     and the period of the bill
    """

    def __init__(self, filename):
        self.filename = filename

    def generate(self, flatmate1, flatmate2, bill):

        pdf = FPDF(orientation='P', unit='pt', format='A4')
        pdf.add_page()

        # Insert title
        pdf.set_font(family='Times', size=24, style='B')
        pdf.cell(w=0, h=80, txt='Flatmate Bill', border=1, align='C', ln=1)

        # Insert Period label and value
        pdf.cell(w=100, h=40, txt='Period:', border=1)
        pdf.cell(w=150, h=40, txt=bill.period, border=1, ln=1)

        # Insert name and due amount of the first flatmate
        pdf.cell(w=100, h=40, txt=flatmate1.name, border=1)
        pdf.cell(w=150, h=40, txt=str(round(flatmate1.pays(bill, flatmate2), 2)), border=1, ln=1)

        # Insert name and due amount of the second flatmate
        pdf.cell(w=100, h=40, txt=flatmate2.name, border=1)
        pdf.cell(w=150, h=40, txt=str(round(flatmate2.pays(bill, flatmate1), 2)), border=1, ln=1)

        pdf.output(f'files/{self.filename}')

        # Open pdf in browser automatically.
        # Change directory to files
        os.chdir('files')
        webbrowser.open(self.filename)


the_bill = Bill(120, 'March 2021')
john = Flatmate('John', 20)
marry = Flatmate('Marry', 25)

print("John pays:", john.pays(the_bill, marry))
print('Marry pays:', marry.pays(the_bill, john))

pdf_report = PdfReport(filename='Report1.pdf')
pdf_report.generate(john, marry, the_bill )