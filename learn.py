import parascode as pc
x = pc.render('CODING', colors=['cyan', 'magenta'], align='center', font='block')
print(x)
pc.cprint("green tg - @Aotpy ! channel - @obitostuffs reset\n")

links = {
    "1": ("HTML", "https://html.com"),
    "2": ("CSS", "https://web.dev/learn/css"),
    "3": ("JavaScript", "https://javascript.info"),
    "4": ("React", "https://reactplay.io"),
    "5": ("Vue", "https://learnvue.co"),
    "6": ("Angular", "https://angular.dev/tutorials"),
    "7": ("Git", "https://git-scm.com/book"),
    "8": ("Web3", "https://learnweb3.io"),
    "9": ("Python", "https://learnpython.org"),
    "10": ("SQL", "https://www.w3schools.com/sql"),
    "11": ("Blockchain", "https://cryptozombies.io"),
    "12": ("Next.js", "https://nextjs.org/learn"),
    "13": ("AI (Basics)", "https://elementsofai.com"),
    "14": ("PHP", "https://phptherightway.com"),
    "15": ("API", "https://rapidapi.com/learn"),
    "16": ("Go", "https://learn-golang.org"),
    "17": ("Rust", "https://rust-lang.org/learn"),
    "18": ("Design Patterns", "https://refactoring.guru"),
    "19": ("TypeScript", "https://www.typescriptlang.org/docs"),
    "20": ("C++", "https://cplusplus.com/doc/tutorial"),
    "21": ("Java", "https://docs.oracle.com/javase/tutorial"),
    "22": ("C#", "https://dotnet.microsoft.com/learn/csharp"),
    "23": ("Swift", "https://swift.org/learn"),
    "24": ("Django", "https://www.djangoproject.com/start"),
    "25": ("Flask", "https://flask.palletsprojects.com/tutorial"),
    "26": ("Docker", "https://www.docker.com/get-started"),
    "27": ("Kubernetes", "https://kubernetes.io/docs/tutorials"),
    "28": ("Linux", "https://linuxjourney.com"),
    "29": ("Cybersecurity", "https://tryhackme.com"),
    "30": ("DevOps", "https://roadmap.sh/devops"),
    "31": ("AWS Cloud", "https://aws.amazon.com/training"),
    "32": ("GCP Cloud", "https://cloudskillsboost.google"),
    "33": ("Azure Cloud", "https://microsoft.com/learn/azure")
}
while True:
    pc.cprint("red === LEARN FOR FREE 🚀 ===\n reset")

    for key, (name, _) in links.items():
        print(f"{key}. {name}")

    print("0. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "0":
        print("Goodbye 👋")
        break

    elif choice in links:
        name, url = links[choice]
        print(f"Opening {name} 🔗...")
        
        pc.link(url)   

    else:
        print("Invalid choice ❌")
