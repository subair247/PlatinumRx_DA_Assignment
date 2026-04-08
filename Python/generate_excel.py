import pandas as pd

def generate_assignment_excel():
    # 1. Prepare Data for 'ticket' sheet (Original PDF + 3 Scalability Test Cases) [cite: 74]
    ticket_data = {
        'ticket_id': ['isu-sjd-457', 'qer-fal-092', 'tkt-test-003', 'tkt-test-004', 'tkt-test-005'],
        'created_at': [
            '2021-08-19 16:45:43', # Official PDF Data
            '2021-08-21 11:09:22', # Official PDF Data
            '2021-08-21 11:30:00', # Test: Same day, Same hour success
            '2021-09-05 09:00:00', # Test: Different day (Failure case)
            '2021-09-10 14:00:00'  # Test: Same day, Different hour (Failure case)
        ],
        'closed_at': [
            '2021-08-22 12:33:32', # Official PDF Data
            '2021-08-21 17:13:45', # Official PDF Data
            '2021-08-21 11:45:00', # Expect: Same Day=1, Same Hour=1
            '2021-09-06 10:00:00', # Expect: Same Day=0, Same Hour=0
            '2021-09-10 16:00:00'  # Expect: Same Day=1, Same Hour=0
        ],
        'outlet_id': ['wrqy-juv-978', '8woh-k3u-23b', '8woh-k3u-23b', 'wrqy-juv-978', 'wrqy-juv-978'],
        'cms_id': ['vew-iuvd-12', 'vew-iuvd-13', 'vew-iuvd-14', 'vew-iuvd-15', 'vew-iuvd-16']
    }

    # 2. Prepare Data for 'feedbacks' sheet [cite: 76]
    feedback_data = {
        'cms_id': ['vew-iuvd-12', 'vew-iuvd-14', 'vew-iuvd-15'],
        'feedback_at': ['2021-08-21 13:26:48', '2021-11-12 10:00:00', '2021-11-15 16:00:00'],
        'feedback_rating': [3, 5, 4]
    }

    # 3. Define File Path
    file_path = 'Spreadsheets/Ticket_Analysis.xlsx'

    # 4. Generate Excel with active formulas
    with pd.ExcelWriter(file_path, engine='xlsxwriter') as writer:
        # Write the dataframes to sheets
        pd.DataFrame(ticket_data).to_excel(writer, sheet_name='ticket', index=False)
        pd.DataFrame(feedback_data).to_excel(writer, sheet_name='feedbacks', index=False)

        # Access xlsxwriter objects for formula writing
        workbook = writer.book
        ws_ticket = writer.sheets['ticket']
        ws_feedback = writer.sheets['feedbacks']

        # --- Phase 2, Q1: Populate ticket_created_at using VLOOKUP [cite: 69] ---
        ws_feedback.write('D1', 'ticket_created_at')
        # Apply VLOOKUP to all rows in the feedback sheet
        for row in range(2, 5): # Covering 3 rows of feedback data
            ws_feedback.write_formula(f'D{row}', f'=IFERROR(VLOOKUP(A{row}, ticket!$E$2:$B$100, 2, FALSE), "No Ticket Record")')

        # --- Phase 2, Q2: Time Analysis Logic [cite: 70-72] ---
        ws_ticket.write('F1', 'Same Day?')
        ws_ticket.write('G1', 'Same Hour?')
        
        # Apply formulas to all 5 rows in the ticket sheet
        for row in range(2, 7):
            # Same Day: Compare the integer (date) part of the timestamps [cite: 71]
            ws_ticket.write_formula(f'F{row}', f'=IF(INT(B{row})=INT(C{row}), 1, 0)')
            # Same Hour: Compare the date AND the hour value 
            ws_ticket.write_formula(f'G{row}', f'=IF(AND(INT(B{row})=INT(C{row}), HOUR(B{row})=HOUR(C{row})), 1, 0)')

    print(f"Successfully generated {file_path} with {len(ticket_data['ticket_id'])} records and active formulas!")

if __name__ == "__main__":
    generate_assignment_excel()