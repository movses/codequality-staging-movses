import android.content.BroadcastReceiver
import android.content.Context
import android.content.Intent
import android.os.Bundle
import android.os.Handler
import android.os.UserHandle
import androidx.localbroadcastmanager.content.LocalBroadcastManager

public class MyIntentBroadcast {
    fun broadcast(intent: Intent,
                  context: Context,
                  user: UserHandle,
                  resultReceiver: BroadcastReceiver,
                  scheduler: Handler,
                  initialCode: Int,
                  initialData: String,
                  initialExtras: Bundle,
                  broadcastPermission: String) {
        // ruleid: AIK_kotlin_broadcast-intents
        context.sendBroadcast(intent)
        // ruleid: AIK_kotlin_broadcast-intents
        context.sendBroadcastAsUser(intent, user)

        // Broadcasting intent with "null" for receiverPermission
        // ruleid: AIK_kotlin_broadcast-intents
        context.sendBroadcast(intent, null)
        // ruleid: AIK_kotlin_broadcast-intents
        context.sendBroadcastAsUser(intent, user, null)
        // ruleid: AIK_kotlin_broadcast-intents
        context.sendOrderedBroadcast(intent, null)
        // ruleid: AIK_kotlin_broadcast-intents
        context.sendOrderedBroadcastAsUser(intent, user, null, resultReceiver,
            scheduler, initialCode, initialData, initialExtras)
    }
}

public class MyIntentBroadcast2 {
    fun broadcast(intent: Intent,
                  context: Context,
                  user: UserHandle,
                  resultReceiver: BroadcastReceiver,
                  scheduler: Handler,
                  initialCode: Int,
                  initialData: String,
                  initialExtras: Bundle,
                  broadcastPermission: String) {

        // ok: AIK_kotlin_broadcast-intents
        context.sendBroadcast(intent, broadcastPermission)
        // ok: AIK_kotlin_broadcast-intents
        context.sendBroadcastAsUser(intent, user, broadcastPermission)
        // ok: AIK_kotlin_broadcast-intents
        context.sendOrderedBroadcast(intent, broadcastPermission)
        // ok: AIK_kotlin_broadcast-intents
        context.sendOrderedBroadcastAsUser(intent, user,broadcastPermission, resultReceiver,
            scheduler, initialCode, initialData, initialExtras)

        // ok: AIK_kotlin_broadcast-intents
        LocalBroadcastManager.getInstance(this).sendBroadcast(intent)
        // ok: AIK_kotlin_broadcast-intents
        androidx.localbroadcastmanager.content.LocalBroadcastManager.getInstance(this).sendBroadcast(intent)

        intent.setPackage("package")
        // ok: AIK_kotlin_broadcast-intents
        context.sendBroadcast(intent)
    }
}