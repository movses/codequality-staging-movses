Imports System

Namespace SastUnitTests.Samples
    Public Class WeakCipherModeSamples

        Public Sub Bad_CipherMode_ECB()
            Using aes As Aes = Aes.Create()
                ' ruleid: AIK_vb_weak_cipher
                aes.Mode = System.Security.Cryptography.CipherMode.ECB
            End Using
        End Sub

        Public Sub Bad_CipherMode_CBC()
            Using aes As Aes = Aes.Create()
                ' ruleid: AIK_vb_weak_cipher
                aes.Mode = CipherMode.CBC
            End Using
        End Sub

        Public Sub Bad_CipherMode_OFB()
            Using aes As Aes = Aes.Create()
                ' ruleid: AIK_vb_weak_cipher
                aes.Mode = CipherMode.OFB
            End Using
        End Sub

        Public Sub Bad_CipherMode_CFB()
            Using aes As Aes = Aes.Create()
                ' ruleid: AIK_vb_weak_cipher
                aes.Mode = CipherMode.CFB
            End Using
        End Sub

        Public Sub Bad_CipherMode_CTS()
            Using aes As Aes = Aes.Create()
                ' ruleid: AIK_vb_weak_cipher
                aes.Mode = CipherMode.CTS
            End Using
        End Sub

        Public Sub Bad_CipherMode_InlineAssignment()
            ' ruleid: AIK_vb_weak_cipher
            Dim mode As CipherMode = CipherMode.ECB
            
            Using aes As Aes = Aes.Create()
                aes.Mode = mode
            End Using
        End Sub

        Public Sub Good_AesGcm()
            Dim key As Byte() = New Byte(31) {}
            
            ' ok: AIK_vb_weak_cipher
            Using aesGcm As New AesGcm(key)

            End Using
        End Sub

        Public Sub Good_NoExplicitMode()
            Using aes As Aes = Aes.Create()
                ' ok: AIK_vb_weak_cipher
                aes.KeySize = 256
            End Using
        End Sub

        Public Sub Bad_ObjectInitializer()
            
            Dim aes As New AesManaged() With {
                .KeySize = 256,
                ' ruleid: AIK_vb_weak_cipher
                .Mode = CipherMode.ECB
            }
        End Sub

        Public Sub Bad_WithBlock()
            Dim aes = Aes.Create()
            
            With aes
                .KeySize = 256
                .Padding = PaddingMode.PKCS7
                ' ruleid: AIK_vb_weak_cipher
                .Mode = CipherMode.CBC
            End With
        End Sub

        Public Sub Bad_FullyQualifiedName()
            Using aes As Aes = Aes.Create()
                ' ruleid: AIK_vb_weak_cipher
                aes.Mode = System.Security.Cryptography.CipherMode.OFB
            End Using
        End Sub

        Public Sub Bad_MethodArgument()
            ' ruleid: AIK_vb_weak_cipher
            ConfigureEncryptionEngine(CipherMode.CFB)
        End Sub

        Private Sub ConfigureEncryptionEngine(mode As CipherMode)
            Using aes As Aes = Aes.Create()
                aes.Mode = mode
            End Using
        End Sub

        Public Function Bad_ConditionalReturn(useLegacySystem As Boolean) As CipherMode
            If useLegacySystem Then
                ' ruleid: AIK_vb_weak_cipher
                Return CipherMode.ECB
            End If
            
            ' ruleid: AIK_vb_weak_cipher
            Return CipherMode.CBC
        End Function

        Public Sub Bad_TernaryOperator(isHighSecurity As Boolean)
            Using aes As Aes = Aes.Create()
                ' ruleid: AIK_vb_weak_cipher
                aes.Mode = If(isHighSecurity, CipherMode.CBC, CipherMode.ECB)
            End Using
        End Sub

        Public Sub Good_VariableNamedLikeEnum()
            ' ok: AIK_vb_weak_cipher
            Dim CipherMode As String = "ECB"
            Console.WriteLine(CipherMode)
        End Sub

        Private Class CustomConfig
            Public Property CipherMode As String
        End Class

    End Class
End Namespace