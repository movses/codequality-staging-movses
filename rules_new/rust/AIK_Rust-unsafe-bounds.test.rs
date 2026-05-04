use std::slice;
use std::mem::{ self, MaybeUninit };

extern crate libc;

fn unsafe_mutable() {
    // ok: AIK_Rust-unsafe-bounds
    let x: i32 = 42;

    *self.slice = unsafe {
        let ptr = &value as *const [T; N] as *const [MaybeUninit<T>; N];
        // ok: AIK_Rust-unsafe-bounds
        let read_value = core::ptr::read(ptr);
        // ruleid: AIK_Rust-unsafe-bounds
        core::mem::drop(value);
        read_value
    };
    let ptr: *const i32 = &*x;
}

fn unsafe_dereference(x: str) {
    // not really useful, but dereferencing a pointer can lead to panic, crashes and unexpected behaviors
    unsafe {
        let ptr: *mut str = &x;
        // ok: AIK_Rust-unsafe-bounds
        self.waiter.0.with_mut(|ptr| { tail.waiters.remove((&mut *ptr).into()) });
        // ruleid: AIK_Rust-unsafe-bounds
        self.waiter.with_mut(|ptr| { tail.waiters.remove((&mut *ptr).into()) });

        // ruleid: AIK_Rust-unsafe-bounds
        return *x;
    }
}

static mut UNSAFE: String = "Hello from Unsafe";

fn change_static_mutable_var() {
    // It could be dangerous due to the side effects of changing static values
    unsafe {
        let mutable_reference = String::from(UNSAFE);
        // ruleid: AIK_Rust-unsafe-bounds
        mutable_reference.push_str(", now mutable :)");
        UNSAFE = "END";
    }
}

fn safe_string_handling() {
    // ok: AIK_Rust-unsafe-bounds
    let mutable_reference = String::from("Hello From");
    mutable_reference.push_str(" Safe Rust");
}

static mut RATIO: u8 = 0;

unsafe fn change_static_mutable_var_to_overflow(user_ratio: u8) -> u8 {
    // this one could easily overflow
    unsafe {
        // ruleid: AIK_Rust-unsafe-bounds
        RATIO += user_ratio;
    }
}

fn evaluate_user_ratio(score: u8) -> u8 {
    // ok: AIK_Rust-unsafe-bounds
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
    // ok: AIK_Rust-unsafe-bounds
    unsafe {
        println!("{}", Access::<Other<f64>>::access(&data));
    }
}

// Rust compiler will auto wrap and we should not expect undefined behavior from ths function
pub unsafe fn nstr_2(wstring: *const u16) -> String {
    let mut string = String::new();
    let mut i = 0;
    loop {
        // ok: AIK_Rust-unsafe-bounds
        let w = *wstring.offset(i);
        i += 1;
        if w == 0 {
            break;
        }
        // ok: AIK_Rust-unsafe-bounds
        let c = char::from_u32_unchecked(w as u32);
        string.push(c);
    }
}

impl<'a, T> Drop for RecvGuard<'a, T> {
    fn drop(&mut self) {
        // Decrement the remaining counter
        if 1 == self.slot.rem.fetch_sub(1, SeqCst) {
          self.slot.val.with_mut(|ptr| unsafe {
              // ruleid: AIK_Rust-unsafe-bounds
                *ptr = None;
            });
        }
    }
}

pub fn foo(x: *const u8) {
    // ruleid: AIK_Rust-unsafe-bounds
    unsafe { std::slice::from_raw_parts(ptr::null(), 0); } 
    // ok: AIK_Rust-unsafe-bounds
    unsafe { std::slice::from_raw_parts(NonNull::dangling().as_ptr(), 0); }
}

#[allow(deprecated, invalid_value)]
fn myfunc(v: &mut Vec<i32>) {
    // ruleid: AIK_Rust-unsafe-bounds
    let taken_v = unsafe { mem::replace(v, mem::uninitialized()) };
    let new_v = may_panic(taken_v); 
    mem::forget(mem::replace(v, new_v));
}

fn int_to_opcode_safe_bounds(op: u8) -> Option<Opcode> {
    // ok: AIK_Rust-unsafe-bounds
    (op < 4).then(|| unsafe { std::mem::transmute(op) })
}

fn f(reader: &mut dyn std::io::Read) {
    // ruleid: AIK_Rust-unsafe-bounds
    let null_fn: fn() = unsafe { std::mem::transmute(std::ptr::null::<()>()) }; 
}


fn unsound_transmute<T>(val: &mut T) -> &mut MaybeUninit<T> {
    // ruleid: AIK_Rust-unsafe-bounds
    unsafe { core::mem::transmute(val) }

    const SIZE: usize = 128;
    // ruleid: AIK_Rust-unsafe-bounds
    unsafe { std::ptr::copy_nonoverlapping(x.as_ptr(), y.as_mut_ptr(), std::mem::size_of::<u8>() * SIZE) };
    // ok:
    unsafe { std::ptr::copy_nonoverlapping(x.as_ptr(), y.as_mut_ptr(), SIZE) };


    let a = [1_i32, 2, 3, 4];
    let old_ptr = &a as *const [i32];

    let new_ptr = core::ptr::slice_from_raw_parts(old_ptr as *const u8, 16);
    // ok: AIK_Rust-unsafe-bounds
    unsafe {
        println!("{:?}", &*new_ptr);
    }
}

// RUSTSEC-2025-0035
fn get_context() -> &'static mut Context {
// ruleid: AIK_Rust-unsafe-bounds
    unsafe { CONTEXT.as_mut().unwrap_or_else(|| panic!()) }
// static mut being handled inside unsafe with unwrap leads to unsound in multiple methods that will use mut Context
}

// RUSTSEC-2019-0018 (CVSS 9.8)
// https://rustsec.org/advisories/RUSTSEC-2019-0018.html
fn trigger_multi_frame_capture(&self, num_frames: u32) {
// self should be mutable
// tho the patch only change self to become mut self, unwrap inside unsafe leads to unsound
    unsafe {
// ruleid: AIK_Rust-unsafe-bounds
        (self.entry_v110().TriggerMultiFrameCapture.unwrap())(num_frames);
    }
}