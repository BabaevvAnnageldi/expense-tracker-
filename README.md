# Expense Tracker                                                                                                            
                                                                                                                               
  A command-line expense tracker built with Python and SQLite.                                                                 
                                                                                                                               
  ![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)                                                                 
  ![SQLite](https://img.shields.io/badge/SQLite-Database-green.svg)                                                            
                                                                                                                               
  ## Why I Built This                                                                                                          
                                                                                                                               
  As a student, I struggled with managing my money. I would spend without thinking and end up broke before the month ended.    
  Sure, I could download any expense tracker from the App Store — there are hundreds of them. But none of them felt *mine*.    
                                                                                                                               
  I wanted something simple. Something I understood completely. Something I could customize whenever I wanted.                 
                                                                                                                               
  So instead of downloading an app, I built one.                                                                               
                                                               
                                                                                                                               
  ## Features                                                                                                                  
                                                                                                                               
  - Add income and expenses with categories                                                                                    
  - View transaction history                                                                                                   
  - Calculate balance (income - expenses)                                                                                      
  - Spending breakdown by category                                                                                             
  - Monthly summaries                                                                                                          
  - Data stored in SQLite database                                                                                             
                                                                                                                               
  ## Installation                                                                                                              
                                                                                                                               
  ```bash                                                                                                                      
  git clone https://github.com/BabaevvAnnageldi/expense-tracker.git                                                            
  cd expense-tracker                                                                                                           
  python expense_tracker.py                                                                                                    
                                                                                                                               
  No external dependencies required - uses Python standard library only.                                                       
                                                                                                                               
  Usage                                                                                                                        
                                                                                                                               
  --- MENU ---                                                                                                                 
  1. Add Expense                                                                                                               
  2. Add Income                                                                                                                
  3. View Transactions                                                                                                         
  4. View Balance                                                                                                              
  5. Category Report                                                                                                           
  6. Monthly Summary                                                                                                           
  7. Delete Transaction                                                                                                        
  8. Exit                                                                                                                      
                                                                                                                               
  Example                                                                                                                      
                                                                                                                               
  Enter choice: 1                                                                                                              
  Categories: Food, Transport, Shopping, Bills, Entertainment, Health, Education, Other                                        
  Category: Food                                                                                                               
  Amount: $25.50                                                                                                               
  Description: Lunch                                                                                                           
                                                                                                                               
  Expense added (ID: 1)                                                                                                        
                                                                                                                               
  Output Examples                                                                                                              
                                                                                                                               
  Balance Summary                                                                                                              
                                                                                                                               
  ========================================                                                                                     
             BALANCE SUMMARY                                                                                                   
  ========================================                                                                                     
    Total Income:   $      3000.00                                                                                             
    Total Expenses: $       850.00                                                                                             
  ----------------------------------------                                                                                     
    Balance:        $      2150.00                                                                                             
  ========================================                                                                                     
                                                                                                                               
  Category Report                                                                                                              
                                                                                                                               
  =============================================                                                                                
           SPENDING BY CATEGORY                                                                                                
  =============================================                                                                                
    Food            $  350.00   41.2%  ########                                                                                
    Transport       $  200.00   23.5%  ####                                                                                    
    Shopping        $  150.00   17.6%  ###                                                                                     
    Bills           $  100.00   11.8%  ##                                                                                      
    Entertainment   $   50.00    5.9%  #                                                                                       
  ---------------------------------------------                                                                                
    TOTAL           $  850.00                                                                                                  
  =============================================                                                                                
                                                                                                                               
  Project Structure                                                                                                            
                                                                                                                               
  expense-tracker/                                                                                                             
  ├── expense_tracker.py   # Main application                                                                                  
  ├── expenses.db          # SQLite database (auto-created)                                                                    
  ├── .gitignore                                                                                                               
  └── README.md                                                                                                                
                                                                                                                               
  Technologies                                                                                                                 
                                                                                                                               
  - Python 3.8+                                                                                                                
  - SQLite3                                                                                                                    
  - Dataclasses                                                                                                                
  - Type Hints                                                                                                                 
                                                                                                                               
  Author                                                                                                                       
                                                                                                                               
  Annageldi Babayev                                                                                                            
  GitHub: https://github.com/BabaevvAnnageldi 
