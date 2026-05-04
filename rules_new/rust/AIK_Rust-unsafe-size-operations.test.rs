use std::slice;
use std::mem::{ self, MaybeUninit, transmute };
use std::mem;

extern crate libc;

fn unsafe_mutable() {
    // ok: AIK_Rust-unsafe-size-operations
    let x: i32 = 42;

    *self.slice = unsafe {
        let ptr = &value as *const [T; N] as *const [MaybeUninit<T>; N];
        // ok: AIK_Rust-unsafe-size-operations
        let read_value = core::ptr::read(ptr);
        read_value
    };
    let ptr: *const i32 = &*x;
}

fn unsafe_dereference(x: str) {
    // not really useful, but dereferencing a pointer can lead to panic, crashes and unexpected behaviors
    unsafe {
        let ptr: *mut str = &x;
        // ok: AIK_Rust-unsafe-size-operations
        self.waiter.0.with_mut(|ptr| { tail.waiters.remove((&mut *ptr).into()) });
    }
}

fn safe_string_handling() {
    // ok: AIK_Rust-unsafe-size-operations
    let mutable_reference = String::from("Hello From");
    mutable_reference.push_str(" Safe Rust");
}

fn evaluate_user_ratio(score: u8) -> u8 {
    // ok: AIK_Rust-unsafe-size-operations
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
    // ok: AIK_Rust-unsafe-size-operations
    unsafe {
        println!("{}", Access::<Other<f64>>::access(&data));
    }
}

// Rust compiler will auto wrap and we should not expect undefined behavior from ths function
pub unsafe fn nstr_2(wstring: *const u16) -> String {
    let mut string = String::new();
    let mut i = 0;
    loop {
        // ok: AIK_Rust-unsafe-size-operations
        let w = *wstring.offset(i);
        i += 1;
        if w == 0 {
            break;
        }
        // ok: AIK_Rust-unsafe-size-operations
        let c = char::from_u32_unchecked(w as u32);
        string.push(c);
    }
}

pub fn test_unchecked(chars: &[c_char; N]) -> Result<&str> {
    // ruleid: AIK_Rust-unsafe-size-operations
    let n = unsafe { chars[0].assume_init_ref() };
}

pub fn maybe_uninit_test() {
    // ruleid: AIK_Rust-unsafe-size-operations
    let x: &i32 = unsafe { mem::zeroed() };
    // ruleid: AIK_Rust-unsafe-size-operations
    let x2: &i32 = unsafe { MaybeUninit::zeroed().assume_init() };
    // ruleid: AIK_Rust-unsafe-size-operations
    let b: bool = unsafe { mem::uninitialized() };
    // ruleid: AIK_Rust-unsafe-size-operations
    let b2: bool = unsafe { MaybeUninit::uninit().assume_init() };
    // ruleid: AIK_Rust-unsafe-size-operations
    let x3: i32 = unsafe { mem::uninitialized() };
    // ruleid: AIK_Rust-unsafe-size-operations
    let x4: i32 = unsafe { MaybeUninit::uninit().assume_init() };
}

pub fn foo(x: *const u8) {
    // ok: AIK_Rust-unsafe-size-operations
    unsafe { std::slice::from_raw_parts(NonNull::dangling().as_ptr(), 0); }
}

#[allow(deprecated, invalid_value)]
fn myfunc(v: &mut Vec<i32>) {
    //  leaving it as todook due to duplicate with other Rust rules
    // todook: AIK_Rust-unsafe-size-operations
    let taken_v = unsafe { mem::replace(v, mem::uninitialized()) };
    let new_v = may_panic(taken_v); 
    mem::forget(mem::replace(v, new_v));
}

fn int_to_opcode_safe_bounds(op: u8) -> Option<Opcode> {
    // ok: AIK_Rust-unsafe-size-operations
    (op < 4).then(|| unsafe { std::mem::transmute(op) })
}

fn int_to_opcode(op: u8) -> Option<Opcode> {
    // ruleid: AIK_Rust-unsafe-size-operations
    (op < 4).then_some(unsafe { std::mem::transmute(op) })
}

fn f(reader: &mut dyn std::io::Read) {
    //  leaving it as todook due to duplicate with other Rust rules
    // todook: AIK_Rust-unsafe-size-operations
    let null_fn: fn() = unsafe { std::mem::transmute(std::ptr::null::<()>()) }; 
    let mut vec: Vec<u8> = Vec::with_capacity(1000);
    // ruleid: AIK_Rust-unsafe-size-operations
    unsafe { vec.set_len(1000); }
    reader.read_exact(&mut vec).unwrap(); 
    let vec = vec![2_u16];
    // ruleid: AIK_Rust-unsafe-size-operations
    let new_vec = unsafe { std::mem::transmute::<_, Vec<u32>>(vec); }
}

// RUSTSEC-2021-0054 (CVSS 7.5) Vulnerable Function
unsafe fn resolve_aligned<T: Archive + ?Sized>(
    &mut self,
    value: &T,
    resolver: T::Resolver,
) -> Result<usize, Self::Error> {
    let pos = self.pos();
    debug_assert!(pos & (mem::align_of::<T::Archived>() - 1) == 0);
// ruleid: AIK_Rust-unsafe-size-operations
    let mut resolved = mem::MaybeUninit::zeroed();
    value.resolve(pos, resolver, &mut resolved);

    let data = resolved.as_ptr().cast::<u8>();
    let len = mem::size_of::<T::Archived>();
    self.write(slice::from_raw_parts(data, len))?;

    Ok(pos)
}

// RUSTSEC-2021-0054 (CVSS 7.5) Patched Function
unsafe fn resolve_aligned_patched_code<T: Archive + ?Sized>(
    &mut self,
    value: &T,
    resolver: T::Resolver,
) -> Result<usize, Self::Error> {
    let pos = self.pos();
    debug_assert!(pos & (mem::align_of::<T::Archived>() - 1) == 0);
// ok: AIK_Rust-unsafe-size-operations
    let mut resolved = mem::MaybeUninit::<T::Archived>::uninit();
    resolved.as_mut_ptr().write_bytes(0, 1);
    value.resolve(pos, resolver, &mut resolved);

    let data = resolved.as_ptr().cast::<u8>();
    let len = mem::size_of::<T::Archived>();
    self.write(slice::from_raw_parts(data, len))?;

    Ok(pos)
}

// RUSTSEC-2023-0087
fn adapted_from_simd_rustsec_2023_0087(
    attrs: StructAttrs,
    ident: Ident,
    generics: Generics,
    fields: Punctuated<Field, Comma>,
) -> proc_macro::TokenStream {
// ruleid: AIK_Rust-unsafe-size-operations
    let mut __res: Self = unsafe{::std::mem::MaybeUninit::uninit().assume_init()};
}

// RUSTSEC-2022-0034
pub fn get_ck_ulong(&self) -> Result<CK_ULONG, Error> {
    self.available_value()?;
    // ruleid: AIK_Rust-unsafe-size-operations
    Ok(unsafe { mem::transmute_copy(&*self.pValue) })
}