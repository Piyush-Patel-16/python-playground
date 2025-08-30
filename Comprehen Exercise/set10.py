country_languages = {
    "India": ["Hindi", "English", "Bengali"],
    "USA": ["English", "Spanish"],
    "Spain": ["Spanish", "Catalan"]
    }


all_languages = {language 
                 for i in country_languages.values() 
                 for language in i}


countries_speaking_english = {english 
                              for english , countries in country_languages.items() 
                              if "English" in countries}

print(all_languages)
print(countries_speaking_english)