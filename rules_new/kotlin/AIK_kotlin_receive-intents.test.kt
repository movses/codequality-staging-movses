import android.content.BroadcastReceiver
import android.content.Context
import android.content.IntentFilter
import android.os.Build
import android.os.Handler
import androidx.annotation.RequiresApi
import androidx.localbroadcastmanager.content.LocalBroadcastManager

class MyIntentReceiver {
    @RequiresApi(api = Build.VERSION_CODES.O)
    fun register(
        context: Context, receiver: BroadcastReceiver?,
        filter: IntentFilter?,
        scheduler: Handler?,
        flags: Int
    ) {
        // ruleid: AIK_kotlin_receive-intents
        context.registerReceiver(receiver, filter)
        // ruleid: AIK_kotlin_receive-intents
        context.registerReceiver(receiver, filter, flags)

        // Broadcasting intent with "null" for broadcastPermission
        // ruleid: AIK_kotlin_receive-intents
        context.registerReceiver(receiver, filter, null, scheduler)
        // ruleid: AIK_kotlin_receive-intents
        context.registerReceiver(receiver, filter, null, scheduler, flags)
    }
}

class MyIntentReceiver {
    @RequiresApi(api = Build.VERSION_CODES.O)
    fun register(
        context: Context, receiver: BroadcastReceiver?,
        filter: IntentFilter?,
        broadcastPermission: String?,
        scheduler: Handler?,
        flags: Int
    ) {
        // ok: AIK_kotlin_receive-intents
        context.registerReceiver(receiver, filter, broadcastPermission, scheduler)
        // ok: AIK_kotlin_receive-intents
        context.registerReceiver(receiver, filter, broadcastPermission, scheduler, flags)

        // ok: AIK_kotlin_receive-intents
        LocalBroadcastManager.getInstance(this).registerReceiver(receiver, filter)
    }
}