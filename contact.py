contacts={}
def add_contact(name,phone):
    contacts[name]=phone
def search_contact(name):
    return contacts.get(name,"Not Found")
if __name__ =="__main__":
    add_contact("Arun","9897969594")
    add_contact("Ram","9897900111")
    print("Arun's number: ",search_contact("Arun"))
    print("Kabir's number: ",search_contact("Kabir"))