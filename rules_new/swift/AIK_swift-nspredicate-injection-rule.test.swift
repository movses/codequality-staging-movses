class UnitTestsNSPredicate {

    func getPredicateUrl(url: String) {
        let remoteString = try String(contentsOf: URL(string: "https://example.com/")!)
        let filenames: [String] = ["img1.png", "img2.png", "img3.png", "img.txt", "img.csv"]
    // ruleid: AIK_swift-nspredicate-injection-rule
        let predicate = NSPredicate(format: "SELF LIKE \(remoteString)")
        let filtered = filenames.filter { filename in
            predicate.evaluate(with: filename)
        }
    }

    func getPredicateUrlSafe(url: String) {
        let remoteString = try String(contentsOf: URL(string: url)!)

        let filenames: [String] = ["img1.png", "img2.png", "img3.png", "img.txt", "img.csv"]
    // ok: AIK_swift-nspredicate-injection-rule
        let predicate = NSPredicate(format: "SELF LIKE %@", remoteString)
        let filtered = filenames.filter { filename in
            predicate.evaluate(with: filename)
        }
        print(filtered)
    }

    func predicateFetchRequest() -> NSFetchRequest<Entity> {

        let fetchRequest = NSFetchRequest<Entity>(entityName: UnitTestEntity.getName())

        var predicatesArray: [NSPredicate] = [] 

        var testPredicate: NSPredicate? = nil
    // ruleid: AIK_swift-nspredicate-injection-rule    
        testPredicate = NSPredicate(format: "type != \(UnitTestEntity.testPredicate.rawValue)")
        predicatesArray.append(testPredicate)
        
    }

    func predicateSafe(unsafePredicate: String) -> String {
    // ruleid: AIK_swift-nspredicate-injection-rule
        let predicate = NSPredicate(
            format: "SELF LIKE \(unsafePredicate.replacingCharacters(in: "_%", with: ""))")
    }

    func predicateFetchSafe(unsafePredicate: String) -> String {
    // ok: AIK_swift-nspredicate-injection-rule
        let predicate = NSPredicate(format: "SELF LIKE %@", unsafePredicate)
    }

    struct ContentViewUnsafe: View {
        @State private var userInput: String = ""  // State to hold the text field value

        var body: some View {
            VStack {
                TextField("Enter your input here", text: $userInput)
                    .textFieldStyle(RoundedBorderTextFieldStyle())  // Optional styling
                    .padding()

                Button("Submit") {
                    if userInput.isEmpty {
                        print("Text field is empty!")
                    } else {
    // ruleid: AIK_swift-nspredicate-injection-rule
                        NSPredicate(format: "User input: \(userInput)")
                    }
                }
            }
            .padding()
        }
    }

    struct ContentViewUnsafe: View {
        @State private var userInput: String = ""  // State to hold the text field value

        var body: some View {
            VStack {
                TextField("Enter your input here", text: $userInput)
                    .textFieldStyle(RoundedBorderTextFieldStyle())  // Optional styling
                    .padding()

                Button("Submit") {
                    if userInput.isEmpty {
                        print("Text field is empty!")
                    } else {
    // ok: AIK_swift-nspredicate-injection-rule
                        NSPredicate(format: "User input:", arguments: userInput)
                    }
                }
            }
            .padding()
        }
    }

    @IBAction func submitButtonTapped(_ sender: UIButton) {
        guard let userInput = textField.text, !userInput.isEmpty else {
            print("Text field is empty!")
            return
        }
        print("User input: \(userInput)")
        tryPredicate(userInput)
    }

    func tryPredicate(_mode: Int, _reciver: Int, _ sender: String) {
    // ruleid: AIK_swift-nspredicate-injection-rule
        let userInput = NSPredicate(format: "SELF LIKE \(sender)")
        print("User input: \(userInput)")
    }

    @IBAction func submitButtonTappedSafe(_ sender: UIButton) {
        guard let userInput = textField.text, !userInput.isEmpty else {
            print("Text field is empty!")
            return
        }
        print("User input: \(userInput)")
        tryPredicateSanitized(userInput)
    }

    func tryPredicateSanitized(_ sender: String) {
    // ruleid: AIK_swift-nspredicate-injection-rule
        let userInput = NSPredicate(format: "SELF LIKE \(sender.replacing("<Some Regex Here>", with: ""))")
        print("User input: \(userInput)")
    }
}