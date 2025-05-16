use std::slice;
use std::mem::{ self, MaybeUninit };

extern crate libc;

fn unsafe_mutable() {
    // ok: AIK_Rust-unsafe-functions
    let x: i32 = 42;

    // ruleid: AIK_Rust-unsafe-functions
    let ptr_x = unsafe {
        *x.get_unchecked_mut((*line_num - 1) as usize);
    }

    // ruleid: AIK_Rust-unsafe-functions
    let x_vec = unsafe { &*x.as_mut_ptr() };

    *self.slice = unsafe {
        let ptr = &value as *const [T; N] as *const [MaybeUninit<T>; N];
        // ok: AIK_Rust-unsafe-functions
        let read_value = core::ptr::read(ptr);
    };
    let ptr: *const i32 = &*x;
}

fn safe_string_handling() {
    // ok: AIK_Rust-unsafe-functions
    let mutable_reference = String::from("Hello From");
    mutable_reference.push_str(" Safe Rust");
}

fn evaluate_user_ratio(score: u8) -> u8 {
    // ok: AIK_Rust-unsafe-functions
    unsafe {
        change_static_mutable_var_to_overflow(score)
    }
}

struct Other<T>(T);

union Data<T> {
    bool_value: bool,
    int_value: i64,
    ptr_value: *const T,
}

trait Access<T> {
    type Output;

    unsafe fn access(&self) -> &Self::Output;
}

impl<T> Access<Other<T>> for Data<T> {
    type Output = T;

    unsafe fn access(&self) -> &Self::Output {
        &*self.ptr_value
    }
}

impl<T> Access<bool> for Data<T> {
    type Output = bool;

    unsafe fn access(&self) -> &Self::Output {
        &self.bool_value
    }
}

impl<T> Access<i64> for Data<T> {
    type Output = i64;

    unsafe fn access(&self) -> &Self::Output {
        &self.int_value
    }
}

fn unsafe_access() {
    let value = 123_f64;
    let data: Data<f64> = Data { ptr_value: &value };

    // This is safe because we just created this with
    // a `f64` and nothing happened in-between.
    // ok: AIK_Rust-unsafe-functions
    unsafe {
        println!("{}", Access::<Other<f64>>::access(&data));
    }
}

fn unsafe_arbitrary_memory_access(alloc: isize) {
    let address = 0x01234usize;
    let r = address as *mut i32;

    // ruleid: AIK_Rust-unsafe-functions
    let values: &[i32] = unsafe { slice::from_raw_parts_mut(r, alloc) };
}

pub fn nstr(wstring: *const u16) -> String {
    let mut string = String::new();

    let mut i = 0;
    loop {
        // ruleid: AIK_Rust-unsafe-functions
        let w = unsafe { *wstring.offset(i) };
        i += 1;
        if w == 0 {
            break;
        }
        // ruleid: AIK_Rust-unsafe-functions
        let c = unsafe { char::from_u32_unchecked(w as u32) };
        string.push(c);
    }
}

// Rust compiler will auto wrap and we should not expect undefined behavior from ths function
pub unsafe fn nstr_2(wstring: *const u16) -> String {
    let mut string = String::new();
    let mut i = 0;
    loop {
        // ok: AIK_Rust-unsafe-functions
        let w = *wstring.offset(i);
        i += 1;
        if w == 0 {
            break;
        }
        // ok: AIK_Rust-unsafe-functions
        let c = char::from_u32_unchecked(w as u32);
        string.push(c);
    }
}

pub fn c_chars_to_str<const N: usize>(chars: &[c_char; N]) -> Result<&str> {
    // ruleid: AIK_Rust-unsafe-functions
    let cstr = unsafe { CStr::from_ptr(chars.as_ptr()) };
}

pub fn test_unchecked(chars: &[c_char; N]) -> Result<&str> {
    // ruleid: AIK_Rust-unsafe-functions
    let get_val = unsafe { chars.get_unchecked_mut(1) };
}

pub fn foo(x: *const u8) {
    // ruleid: AIK_Rust-unsafe-functions
    unsafe { *x }
    // ok: AIK_Rust-unsafe-functions
    unsafe { std::slice::from_raw_parts(NonNull::dangling().as_ptr(), 0); }
}

fn int_to_opcode(op: u8) -> Option<Opcode> {
    // ok: AIK_Rust-unsafe-functions
    (op < 4).then(|| unsafe { std::mem::transmute(op) })
}

fn f(reader: &mut dyn std::io::Read) {
    // ruleid: AIK_Rust-unsafe-functions
    let x = unsafe { (&() as *const ()).offset(1); } 
}


fn unsound_transmute<T>(val: &mut T) -> &mut MaybeUninit<T> {
    let a = [1_i32, 2, 3, 4];
    let old_ptr = &a as *const [i32];

    let new_ptr = core::ptr::slice_from_raw_parts(old_ptr as *const u8, 16);
    // ok: AIK_Rust-unsafe-functions
    unsafe {
        println!("{:?}", &*new_ptr);
    }
}

// RUSTSEC-2024-0435
// https://github.com/FyroxEngine/Fyrox/issues/630
fn visit(&mut self, name: &str, visitor: &mut Visitor) -> VisitResult {
    if visitor.reading {
        if let Some(field) = visitor.find_field(name) {
            match &field.kind {
                FieldKind::BinaryBlob(data) => {
                    let mut bytes = std::mem::ManuallyDrop::new(data.clone());
                    // SAFETY: This is kinda safe, but may cause portability issues because of various byte order.
                    // However it seems to be fine, since big-endian is pretty much dead and unused nowadays.
                    // ruleid: AIK_Rust-unsafe-functions
                    *self.vec = unsafe {
                        Vec::from_raw_parts(
                            bytes.as_mut_ptr() as *mut T,
                            bytes.len() / std::mem::size_of::<T>(),
                            bytes.capacity() / std::mem::size_of::<T>(),
                        )
                    };
                    Ok(())
                }
                _ => Err(VisitError::FieldTypeDoesNotMatch),
            }
        } else {
            Err(VisitError::FieldDoesNotExist(name.to_owned()))
        }
    } else if visitor.find_field(name).is_some() {
        Err(VisitError::FieldAlreadyExists(name.to_owned()))
    } else {
        let node = visitor.current_node();
        let len_bytes = self.vec.len() * std::mem::size_of::<T>();
        let mut bytes = Vec::<u8>::with_capacity(len_bytes);
        bytes.extend_from_slice(unsafe {
            std::slice::from_raw_parts(self.vec.as_ptr() as *const u8, len_bytes)
        });
        node.fields
            .push(Field::new(name, FieldKind::BinaryBlob(bytes)));
        Ok(())
    }
}

// RUSTSEC-2024-0408
// https://github.com/tikv/pprof-rs/issues/232
fn next(&mut self) -> Option<Self::Item> {
    if self.index < self.buffer.len() {
        self.index += 1;
        Some(&self.buffer[self.index - 1])
    } else {
        let length = self.file_vec.len() / std::mem::size_of::<T>();
// ruleid: AIK_Rust-unsafe-functions
        let ts =
            unsafe { std::slice::from_raw_parts(self.file_vec.as_ptr() as *const T, length) };
        if self.index - self.buffer.len() < ts.len() {
            self.index += 1;
            Some(&ts[self.index - self.buffer.len() - 1])
        } else {
            None
        }
    }
}
