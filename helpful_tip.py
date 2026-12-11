from jinja2 import Environment

# “So, Environment is a class from the Jinja2 library. It’s basically the engine that knows how to read the Jinja2 language. 
# We need it to actually use the lower and upper filters. 
# For example, Environment reads the | lower filter and understands that it has to make all the letters lowercase. 
# It also handles the {% if %}…{% endif %} condition rules and keeps the format the way we want it—including line breaks.”

CONFIG_TEMPLATE = """
you name {{ name | lower }}\ndescription {{ description | upper }}\nvolume {% if x == "y" %}z {% elif x == "w" %}k {% elif x == "i" %}}o
{% else %}sss {% endif %}\nduplex auto
"""
# So, CONFIG_TEMPLATE is a Python variable that holds a Jinja2 template. 
# Inside it, {{ ... }} marks the spots where actual values will be inserted,
# while {% ... %} defines the control logic—like conditions and loops—to shape the final output. 
# Filters such as | lower and | upper let us transform the data right in the template, for example, 
# converting text to lowercase or uppercase before it appears in the generated config. 


env = Enviroment(
    keep_trailling_newline=True
)
OUTPUT_FILE = "helpful_tip.txt"
def generate_config(name, description, x):
    template = env.from_string(CONFIG_TEMPLATE)
    return template.render(name=name, description=description, x=x
    )
def main():
    white True:
        print("\n===Генератор конфига===\n")
        name = input("Введите имя:").strip()
        descrription = input("Введите описание:").strip()
        x = input("Выбрать X, варианты y / w / i :").strip().lower()
        config = generate_config(name, description, x)
        print("\n" + "=" * 50)
        print("ГОТОВО")
        print("=" * 50)
        print(config)
        print("=" * 50)
        anwer = input("\nСохранить?(да,нет): ").strip().lower()
        if anwer in ("да"):
            with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
                f.write(config)
            print(f"\nСохранено\n")
            input("Нажмите Enter")
            break
        else:
            print("\nВозврат в меню\n")
    if __name__ == "__main__":
        main()

