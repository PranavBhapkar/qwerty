class ChaiUtils:
    
    @staticmethod
    def clean_ingridients(text):
      return  [item.strip() for item in text.split(",")]
            
row = " water , milk , ginger ,  honey  "

cleaned = ChaiUtils.clean_ingridients(row)

print(cleaned)
