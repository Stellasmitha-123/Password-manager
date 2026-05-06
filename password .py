import pyperclip
password={'snap':'abc@123',
          'insta':'scr#34',
          'gmail':'cde$34',
          }
account=input('enter the account name')
if account in password:
    pyperclip.copy(password[account])
    print('password copied to clipboard')
else:
    print('password copied not found')
