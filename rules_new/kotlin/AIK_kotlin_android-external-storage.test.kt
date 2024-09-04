import android.content.Context

class AccessExternalFiles {

    fun accessFiles(Context: context) {
        // ruleid: AIK_kotlin_android-external-storage
        context.getExternalFilesDir(null)
        // ruleid: AIK_kotlin_android-external-storage
        context.getExternalFilesDir = null
        // ruleid: AIK_kotlin_android-external-storage
        getExternalFilesDir = null
    }
}