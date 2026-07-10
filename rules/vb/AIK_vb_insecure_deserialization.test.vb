Imports System
Imports System.IO
Imports System.Collections.Generic
Imports System.Runtime.CompilerServices
Imports System.Runtime.Serialization.Formatters.Binary
Imports System.Runtime.Serialization.Formatters.Soap
Imports System.Runtime.Serialization
Imports System.Xml
Imports System.Xml.Serialization
Imports System.Text
Imports System.Threading.Tasks
Imports Newtonsoft.Json
Imports Newtonsoft.Json.Linq
Imports System.Web.UI
Imports System.Web.Script.Serialization
Imports System.Resources

Namespace InsecureDeserialization

    Public Class InsecureBinaryFormatterDeserialization
        Public Function XmlSerializerDeserialization(xmlReader As XmlReader) As Object
            Dim binaryFormatter As New BinaryFormatter()
            ' ok: AIK_vb_insecure_deserialization 
            Return System.Text.Json.JsonSerializer.Deserialize(Of Object)(xmlReader)
        End Function

        Public Sub BinaryFormatterDeserialization(json As String)
            Try
                Dim binaryFormatter As New BinaryFormatter()
                Dim memoryStream As New MemoryStream(Encoding.UTF8.GetBytes(json))
                
                ' ruleid: AIK_vb_insecure_deserialization
                binaryFormatter.Deserialize(memoryStream)
                memoryStream.Close()
            Catch e As Exception
                Console.WriteLine(e)
            End Try

            Dim deserializeHandler = Async Function(requestBody As Stream) As Task(Of Object)
                Using reader As New StreamReader(requestBody)
                    Dim jsonContent = Await reader.ReadToEndAsync()

                    Dim settings As New JsonSerializerSettings With {
                        .TypeNameHandling = TypeNameHandling.All
                    }
                    
                    ' ruleid: AIK_vb_insecure_deserialization
                    Dim result = JsonConvert.DeserializeObject(jsonContent, settings)

                    Return result
                End Using
            End Function
        End Sub
    End Class

    Public Class InsecureJsonSerialize
        Public Sub Deserialize(json As String)
            Dim settings As New JsonSerializerSettings With {
                .TypeNameHandling = TypeNameHandling.Auto,
                .SerializationBinder = Nothing
            }
            Dim serializer As JsonSerializer = JsonSerializer.Create(settings)
			Dim settings2 As New JsonSerializerSettings With {
				.TypeNameHandling = TypeNameHandling.None
            }
			Dim foobar As JsonSerializer = JsonSerializer.Create(settings2)
            Dim token As JToken = JToken.Parse(json)        
            ' ruleid: AIK_vb_insecure_deserialization
            Dim o As Object = token.ToObject(Of Object)(serializer)
            ' ok: AIK_vb_insecure_deserialization
			Dim o2 As Object = token.ToObject(Of Object)(foobar)
        End Sub

        Public Sub DeserializeSafeNoSettings(json As String)
            Dim serializer As JsonSerializer = JsonSerializer.Create()

            Dim token As JToken = JToken.Parse(json)
            
            ' ok: AIK_vb_insecure_deserialization
            Dim o As Object = token.ToObject(Of Object)(serializer)
        End Sub

        Public Sub Deserialize_safe(json As String)
            Dim settings As New JsonSerializerSettings With {
                .TypeNameHandling = TypeNameHandling.None
            }
            Dim serializer As JsonSerializer = JsonSerializer.Create(settings)

            Dim token As JToken = JToken.Parse(json)
            
            ' ok: AIK_vb_insecure_deserialization
            Dim o As Object = token.ToObject(Of Object)(serializer)
        End Sub

        Public Sub DeserializeUnsafe(Of T)(json As String)
            Dim vulnerableSettings As New JsonSerializerSettings With {
                .TypeNameHandling = TypeNameHandling.Auto
            }

            Dim serializer As JsonSerializer = JsonSerializer.Create(vulnerableSettings)
            
            ' ruleid: AIK_vb_insecure_deserialization
            Dim x As Object = JsonConvert.DeserializeObject(Of T)(json, vulnerableSettings)
        End Sub
    End Class

    Public Class EnumUtilities
        Public Shared Function AllFlags(Of TEnum As Structure)() As TEnum
            ' ok: AIK_vb_insecure_deserialization
            Return DirectCast([Enum].ToObject(GetType(TEnum), Not 0L), TEnum)
        End Function

        Public Shared Function FieldToEnum(fieldValue As Object, enumType As Type) As [Enum]
            ' ok: AIK_vb_insecure_deserialization
            Return DirectCast([Enum].ToObject(enumType, fieldValue), [Enum])
        End Function
    End Class

    Public Class ExampleClass
        Public Function DeserializeBookRecord(reader As JsonReader) As Object
            Dim jsonSerializer As New JsonSerializer()
            jsonSerializer.TypeNameHandling = TypeNameHandling.Auto
            ' ok: AIK_vb_insecure_deserialization
			jsonSerializer2.Deserialize(Of Object)(reader)

            ' ruleid: AIK_vb_insecure_deserialization
            Return jsonSerializer.Deserialize(Of Object)(reader)
        End Function

		Public Function DeserializeBookRecord2(reader As JsonReader) As Object
			Dim jsonSerializer2 As New JsonSerializer()
' ok:  AIK_vb_insecure_deserialization
			jsonSerializer2.Deserialize(Of Object)(reader)

            Return jsonSerializer.Deserialize(Of Object)(reader)
        End Function

        Public Function DeserializeBookRecord(s As String) As Object
            Dim settings As New JsonSerializerSettings()
            settings.TypeNameHandling = TypeNameHandling.Auto
            settings.SerializationBinder = New BookRecordSerializationBinder()
            
            ' ok: AIK_vb_insecure_deserialization
            Return JsonConvert.DeserializeObject(Of Object)(s, settings)
        End Function
    End Class

    Public Class InsecureXmlSerializerDeserialization
        Public Function XmlSerializerDeserialization(Of T)(xmlReader As XmlReader) As T
            Dim serializer As New XmlSerializer(GetType(T))
            ' ok: AIK_vb_insecure_deserialization 
            Return CType(If(serializer.CanDeserialize(xmlReader), serializer.Deserialize(xmlReader), Nothing), T)
        End Function
    End Class

    Public Class Account
        Public Property Email As String
        Public Property Active As Boolean
        Public Property CreatedDate As DateTime
        Public Property Roles As IList(Of String)
    End Class

    Public Class Movie
        Public Property Name As String
        Public Property Year As Integer
    End Class

    Public Class Person
        Public Property FirstName As String
        Public Property LastName As String
        Public Property ID As Integer
    End Class

    Public Class UnsafeApiVuln
        Public Shared Sub ReadObject(fileName As String)
            Console.WriteLine("Deserializing an instance of the object.")
            Dim fs As New FileStream(fileName, FileMode.Open)
            Dim reader As XmlDictionaryReader = XmlDictionaryReader.CreateTextReader(fs, New XmlDictionaryReaderQuotas())
            Dim ser As New NetDataContractSerializer()
            
            Dim serializer As New JsonSerializer()
            
            ' ok: AIK_vb_insecure_deserialization
            Dim movie2 As Movie = DirectCast(serializer.Deserialize(New StreamReader(fs), GetType(Movie)), Movie)
            
            ' ok: AIK_vb_insecure_deserialization
            Dim account As Account = JsonConvert.DeserializeObject(Of Account)("{}")
            
            ' ruleid: AIK_vb_insecure_deserialization
            Dim deserializedPerson As Person = DirectCast(ser.ReadObject(reader, True), Person)
            
            fs.Close()
            Console.WriteLine(String.Format("{0} {1}, ID: {2}", deserializedPerson.FirstName, deserializedPerson.LastName, deserializedPerson.ID))
        End Sub

        Private Function GetSerializer(fs As FileStream) As Object
            Dim serializer As New NetDataContractSerializer()
            serializer.Binder = New DefaultMessageSerlilizer.IlMergeBinder()
            
            ' ok: AIK_vb_insecure_deserialization
            Return Nothing 
        End Function

        Private Shared Sub Serialize(customers As List(Of String), fs As FileStream)
            Dim BF As New BinaryFormatter()
            Try
                ' ok: AIK_vb_insecure_deserialization 
                BF.Serialize(fs, customers)
                Console.WriteLine("Successfully Serialized")
            Catch ex As Exception
                Console.WriteLine("Unable to Serialize")
            End Try
        End Sub

        Private Shared Function Deserialize(fs As FileStream) As List(Of String)
            Dim BF As New BinaryFormatter()
            Dim LS As List(Of String) = Nothing
            Try
                ' ruleid: AIK_vb_insecure_deserialization
                LS = DirectCast(BF.Deserialize(fs), List(Of String))
                Console.WriteLine("Successfully Deserialized")
            Catch ex As Exception
                Console.WriteLine("Unable to Deserialize")
            End Try
            Return LS
        End Function

        Public Shared Function BinaryFormatterDeserialize(base64 As String) As String
            Try
                Dim data As Byte() = Convert.FromBase64String(base64)
                Using ms As New MemoryStream(data)
                    Dim bf As New BinaryFormatter() 
                    
                    ' ruleid: AIK_vb_insecure_deserialization
                    Dim obj As Object = bf.Deserialize(ms)
                    Return "Object deserialized: " & If(obj Is Nothing, "(null)", obj.ToString())
                End Using
            Catch ex As Exception
                Return "Error: " & ex.Message
            End Try
        End Function

        Public Shared Function SoapFormatterDeserialize(base64 As String) As String
            Try
                Dim data = Convert.FromBase64String(base64)
                Using ms As New MemoryStream(data)
                    Dim sf As New SoapFormatter()
                    
                    ' ruleid: AIK_vb_insecure_deserialization
                    Dim obj = sf.Deserialize(ms)
                    Return "Object deserialized: " & If(obj Is Nothing, "(null)", obj.ToString())
                End Using
            Catch ex As Exception
                Return "Error: " & ex.Message
            End Try
        End Function
    End Class

    Public Class MisconfigVuln
        Public Shared Function SafeJsonTypeNameHandling(json As String) As String
            Try
                Dim settings As New JsonSerializerSettings With {
                    .TypeNameHandling = TypeNameHandling.None
                }

                ' ok: AIK_vb_insecure_deserialization
                Dim obj As Object = JsonConvert.DeserializeObject(json, settings)
                Return "Deserialized → " & If(obj IsNot Nothing, obj.GetType().FullName, "(null)")
            Catch ex As Exception
                Return "Error: " & ex.Message
            End Try
        End Function

        Public Shared Function JsonNetTypeNameHandlingAll(json As String) As String
            Try
                Dim settings As New JsonSerializerSettings With {
                    .TypeNameHandling = TypeNameHandling.All
                }

                ' ruleid: AIK_vb_insecure_deserialization
                Dim obj As Object = JsonConvert.DeserializeObject(json, settings)
                Return "Deserialized → " & If(obj IsNot Nothing, obj.GetType().FullName, "(null)")
            Catch ex As Exception
                Return "Error: " & ex.Message
            End Try
        End Function
    End Class
    
    Public Class AdditionalMissingTests
    
        Public Sub InsecureLosFormatter(payload As String)
            Dim formatter As New LosFormatter()
            ' ruleid: AIK_vb_insecure_deserialization
            Dim obj = formatter.Deserialize(payload)
        End Sub

        Public Sub InsecureObjectStateFormatter(payload As String)
            Dim formatter As New ObjectStateFormatter()
            ' ruleid: AIK_vb_insecure_deserialization
            Dim obj = formatter.Deserialize(payload)
        End Sub

        Public Sub InsecureJavaScriptSerializer(json As String)
            Dim resolver As New SimpleTypeResolver()
            Dim serializer As New JavaScriptSerializer(resolver)
            
            ' ruleid: AIK_vb_insecure_deserialization
            Dim obj = serializer.Deserialize(Of Object)(json)
        End Sub

        Public Sub SafeJavaScriptSerializer(json As String)
            Dim serializer As New JavaScriptSerializer()
            
            ' ok: AIK_vb_insecure_deserialization
            Dim obj = serializer.Deserialize(Of Object)(json)
        End Sub
    End Class
    
    Public Class HiddenSinks
        Public Sub InsecureResourceReader(filePath As String)
            ' ruleid: AIK_vb_insecure_deserialization
            Using reader As New ResourceReader(filePath)
                For Each dict In reader
                    
                    Dim val = dict.Value 
                Next
            End Using
        End Sub
        
        Public Sub UnsafeDataContractSerializer(xml As String, resolver As XmlDictionaryString)
            Dim dcs As New DataContractSerializer(GetType(Object), Nothing, Integer.MaxValue, False, False, Nothing, New MyInsecureResolver())
            
            Using fs As New MemoryStream(Encoding.UTF8.GetBytes(xml))
                ' ruleid: AIK_vb_insecure_deserialization
                Dim obj = dcs.ReadObject(fs)
            End Using
        End Sub
        
        Public Sub SafeDataContractSerializer(xml As String)
            Dim dcs As New DataContractSerializer(GetType(Object))
            Using fs As New MemoryStream(Encoding.UTF8.GetBytes(xml))
                ' ok: AIK_vb_insecure_deserialization
                Dim obj = dcs.ReadObject(fs)
            End Using
        End Sub
    End Class

    Public Class MissingSinkAndSanitizerTests

        Public Sub InsecureBinaryMessageFormatter(messageStream As Stream)
            Dim formatter As New System.Messaging.BinaryMessageFormatter()
            Dim message As New System.Messaging.Message()
            message.Formatter = formatter
            
            ' ruleid: AIK_vb_insecure_deserialization
            Dim obj = CType(formatter, System.Messaging.BinaryMessageFormatter).Read(messageStream)
        End Sub

        Public Sub InsecureXmlMessageFormatter(messageStream As Stream)
            Dim formatter As New System.Messaging.XmlMessageFormatter(New String() {"System.String,mscorlib"})
            
            ' ruleid: AIK_vb_insecure_deserialization
            Dim obj = formatter.Read(messageStream)
        End Sub

        Public Sub GenericCatchAllSinks(payload As String)
            Dim customWrapper As New MyCompanySerializerWrapper()
            
            ' ruleid: AIK_vb_insecure_deserialization
            customWrapper.UnsafeDeserialize(payload)
            
            ' ruleid: AIK_vb_insecure_deserialization
            customWrapper.DeserializeFromString(payload)
            
            ' ruleid: AIK_vb_insecure_deserialization
            customWrapper.DeserializeRequest(payload)
        End Sub

        Public Sub SafeJsonWithBinderPropertyAssignment(json As String)
            Dim settings As New JsonSerializerSettings()
            settings.TypeNameHandling = TypeNameHandling.All
            
            settings.SerializationBinder = New SafeCustomSerializationBinder()
            
            ' ok: AIK_vb_insecure_deserialization
            Dim obj = JsonConvert.DeserializeObject(json, settings)
        End Sub

        Public Sub SafeNetDataContractSerializer(xmlPayload As String)
            Dim ser As New NetDataContractSerializer()
            
            ser.Binder = New SafeCustomSerializationBinder()
            
            Using fs As New MemoryStream(Encoding.UTF8.GetBytes(xmlPayload))
                Dim reader As XmlDictionaryReader = XmlDictionaryReader.CreateTextReader(fs, New XmlDictionaryReaderQuotas())
                
                ' ok: AIK_vb_insecure_deserialization
                Dim obj = ser.ReadObject(reader, True)
            End Using
        End Sub
        
        Public Sub UnsafeDataContractSerializer9Params(xml As String)
            Dim dcs As New DataContractSerializer(GetType(Object), "root", "namespace", Nothing, Integer.MaxValue, False, False, Nothing, New MyInsecureResolver())
            Using fs As New MemoryStream(Encoding.UTF8.GetBytes(xml))
                ' ruleid: AIK_vb_insecure_deserialization
                Dim obj = dcs.ReadObject(fs)
            End Using
        End Sub

        Public Sub UnsafeDataContractSerializerSettingsProperty(xml As String)
            Dim settings As New DataContractSerializerSettings()
            settings.DataContractResolver = New MyInsecureResolver()
            
            Dim dcs As New DataContractSerializer(GetType(Object), settings)
            Using fs As New MemoryStream(Encoding.UTF8.GetBytes(xml))
                ' ruleid: AIK_vb_insecure_deserialization
                Dim obj = dcs.ReadObject(fs)
            End Using
        End Sub

    End Class
    
    Public Class MyCompanySerializerWrapper
        Public Sub UnsafeDeserialize(payload As String)
        End Sub
        Public Sub DeserializeFromString(payload As String)
        End Sub
        Public Sub DeserializeRequest(payload As String)
        End Sub
    End Class
    
    Public Class SafeCustomSerializationBinder
        Inherits SerializationBinder
        Public Overrides Function BindToType(assemblyName As String, typeName As String) As Type
            Return GetType(String)
        End Function
    End Class

    Public Class DeserializationTests
        <TestCase("{""$type"":""System.IO.FileInfo, mscorlib"",""IsReadOnly"":true}")>
        <TestCase("{""$type"":""Some.Harmless.Class, MyAssembly""}")>
        Public Function TestVulnerableDeserialization(payload As String) As Boolean
            Dim settings As New JsonSerializerSettings With {
                .TypeNameHandling = TypeNameHandling.All
            }
            ' ok: AIK_vb_insecure_deserialization
            Dim result = JsonConvert.DeserializeObject(payload, settings)
            Return result IsNot Nothing
            
        End Function
    End Class

    Public Class ExtraTests

        Public Sub UnsafeDataContractSerializerSettingsWith(xml As String)
            Dim settings As New DataContractSerializerSettings With {
                .DataContractResolver = New MyInsecureResolver()
            }
            Dim dcs As New DataContractSerializer(GetType(Object), settings)
            Using fs As New MemoryStream(Encoding.UTF8.GetBytes(xml))
                ' ruleid: AIK_vb_insecure_deserialization
                Dim obj = dcs.ReadObject(fs)
            End Using
        End Sub

        Public Sub InsecureJsonInlineSettings(json As String)
            ' ruleid: AIK_vb_insecure_deserialization
            Dim result = JsonConvert.DeserializeObject(json, New JsonSerializerSettings With {
                .TypeNameHandling = TypeNameHandling.Objects
            })
        End Sub

        Public Sub InsecureJsonPropertyAssignment(json As String)
            Dim settings As New JsonSerializerSettings()
            settings.TypeNameHandling = TypeNameHandling.Arrays
            
            ' ruleid: AIK_vb_insecure_deserialization
            Dim result = JsonConvert.DeserializeObject(json, settings)
        End Sub

        Public Sub NetDataContractInlineCast(stream As Stream, formatter As Object)
            
            ' ruleid: AIK_vb_insecure_deserialization
            Dim obj = (TryCast(formatter, NetDataContractSerializer)).ReadObject(stream)
        End Sub

        Public Sub JavaScriptSerializerInlineResolver(json As String)
            Dim serializer As New JavaScriptSerializer(New SimpleTypeResolver())
            
            ' ruleid: AIK_vb_insecure_deserialization
            Dim obj = serializer.Deserialize(Of Object)(json)
        End Sub

    End Class
End Namespace

Namespace Domain.Vulnerabilities
    <Extension()>
    Public Module InsecureExtensionContainer

        <Extension()>
        Public Function DeserializeUnsafe(Of T)(input As String) As T
            Dim settings As New JsonSerializerSettings With {
                .TypeNameHandling = TypeNameHandling.All
            }
            ' ruleid: AIK_vb_insecure_deserialization
            Return JsonConvert.DeserializeObject(Of T)(input, settings)
        End Function

    End Module
End Namespace

