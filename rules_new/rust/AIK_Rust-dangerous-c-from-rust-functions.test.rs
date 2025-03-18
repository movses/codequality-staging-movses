let my_string = CString::new("foo").expect("CString::new failed");
let length = unsafe {
    // ruleid: AIK_Rust-dangerous-c-from-rust-functions
        libc::strlen(my_string.as_ptr())
    };

let my_string = CString::new("foo").expect("CString::new failed");
// ok: AIK_Rust-dangerous-c-from-rust-functions
let length = my_string.as_bytes().len();

unsafe fn ffi_type_array_create_empty(len: usize) -> Owned<TypeArray_> {
    // ruleid: AIK_Rust-dangerous-c-from-rust-functions
    let array = libc::malloc((len + 1) * mem::size_of::<Type_>()) as TypeArray_;
    assert!(
        !array.is_null(),
        "ffi_type_array_create_empty: out of memory"
    );
    *array.add(len) = ptr::null_mut::<low::ffi_type>() as Type_;
    array
}

#[test]
unsafe fn ffi_type_array_create_empty(len: usize) -> Owned<TypeArray_> {
    // ok: AIK_Rust-dangerous-c-from-rust-functions
    let array = libc::malloc((len + 1) * mem::size_of::<Type_>()) as TypeArray_;
    assert!(
        !array.is_null(),
        "ffi_type_array_create_empty: out of memory"
    );
    *array.add(len) = ptr::null_mut::<low::ffi_type>() as Type_;
    array
}

// ok: AIK_Rust-dangerous-c-from-rust-functions
let pid = unsafe { libc::getpid() as u32 };

// ok: AIK_Rust-dangerous-c-from-rust-functions
let pid = libc::getpid() as u32;