@UIApplicationMain
class AppDelegate: UIApplicationDelegate {
    
    var someWindow: UIWindow?
            
    func application(_ application: UIApplication, didFinishLaunchingWithOptions launchOptions: [UIApplication.LaunchOptionsKey: Any]?) -> Bool {
        return true
    }
        
    // ok: AIK_swift-exposed-when-backgrounding
    func applicationDidEnterBackground(_ application: UIApplication) {
        someWindow.isHidden = true
    }

    // ruleid: AIK_swift-exposed-when-backgrounding
    func applicationDidEnterBackground(_ application: UIApplication) {
        someWindow.isHidden = false
    }

    // ok: AIK_swift-exposed-when-backgrounding
    func applicationDidEnterBackground(_ application: UIApplication) {
        someWindow.addSubview(b)
    }

    // ruleid: AIK_swift-exposed-when-backgrounding
    func applicationDidEnterBackground(_ application: UIApplication) {
        // nothing
    }

    // ruleid: AIK_swift-exposed-when-backgrounding
    func applicationDidEnterBackground(_ application: UIApplication) {
        let a = 3
    }

    // ruleid: AIK_swift-exposed-when-backgrounding
    func applicationDidEnterBackground(_ application: UIApplication) {
        resetSystem()
    }
}

@UIApplicationMain
class AppDelegate: UIApplicationDelegate {
    
    var someWindow: UIWindow?
            
    func application(_ application: UIApplication, didFinishLaunchingWithOptions launchOptions: [UIApplication.LaunchOptionsKey: Any]?) -> Bool {
        return true
    }
        
    // ok: AIK_swift-exposed-when-backgrounding
    func applicationDidEnterBackground(_ application: UIApplication) {
        someWindow.addSubview(a)
    }
}

@UIApplicationMain
class AppDelegate: UIApplicationDelegate {
    
    var someWindow: UIWindow?
            
    func application(_ application: UIApplication, didFinishLaunchingWithOptions launchOptions: [UIApplication.LaunchOptionsKey: Any]?) -> Bool {
        return true
    }
    
    // ruleid: AIK_swift-exposed-when-backgrounding
    func applicationDidEnterBackground(_ application: UIApplication) {
        let a = 4
    }

}

@UIApplicationMain
class AppDelegate: UIApplicationDelegate {
    
    var someWindow: UIWindow?
            
    func application(_ application: UIApplication, didFinishLaunchingWithOptions launchOptions: [UIApplication.LaunchOptionsKey: Any]?) -> Bool {
        return true
    }
    
    // ruleid: AIK_swift-exposed-when-backgrounding
    func applicationDidEnterBackground(_ application: UIApplication) {
        resetSystem()
    }
}