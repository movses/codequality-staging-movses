import {useRouter} from 'next/router';

const router = useRouter();

// ruleid: AIK_ts_eval_nodejs
eval(router.query.test);

function greet(name) {
    // ruleid: AIK_ts_eval_nodejs
    eval(name);
}

const greet = function some(name) {
    // ruleid: AIK_ts_eval_nodejs
    eval(name);
}

const greet = function ({name}) {
    // ruleid: AIK_ts_eval_nodejs
    eval(name);
};

// ruleid: AIK_ts_eval_nodejs
const greet = (name) => eval(name);

const greet = (name) => {
    // ruleid: AIK_ts_eval_nodejs
    return eval(name);
};

// ruleid: AIK_ts_eval_nodejs
const square = name => eval(name);

const obj = {
    greet(name) {
        // ruleid: AIK_ts_eval_nodejs
        return eval(name);
    }
};

const obj = {
    greet: function (name) {
        // ruleid: AIK_ts_eval_nodejs
        return eval(name);
    }
};

class A {
    greet(name) {
        // ruleid: AIK_ts_eval_nodejs
        return eval(name);
    }

    static greet(name) {
        // ruleid: AIK_ts_eval_nodejs
        return eval(name);
    }

    // ruleid: AIK_ts_eval_nodejs
    greet = (name) => eval(name);
}

function A() {
}

A.prototype.greet = function (name) {
    // ruleid: AIK_ts_eval_nodejs
    return eval(name);
};

async function load(name) {
    // ruleid: AIK_ts_eval_nodejs
    return await eval(name);
}

arr.map(function (name) {
// ruleid: AIK_ts_eval_nodejs
    return eval(name);
});

function greet(name: string): string {
    // ruleid: AIK_ts_eval_nodejs
    return eval(name);
}

// ruleid: AIK_ts_eval_nodejs
const identity = <T>(name: T): T => eval(name);

class B {
    private greet(name: string) {
        // ruleid: AIK_ts_eval_nodejs
        return eval(name);
    }
}

function greet(name = "world") {
    // ruleid: AIK_ts_eval_nodejs
    return eval(name);
}

function display({name, age}) {
    // ruleid: AIK_ts_eval_nodejs
    return eval(age);
}

// ruleid: AIK_ts_eval_nodejs
const greet = ({name, age}) => eval(name);

app.get("/test", (req, res) => {
    // ruleid: AIK_ts_eval_nodejs
    return eval(req.body);
});

app.get("/", (req, res) => {
    function helper() {
        // ruleid: AIK_ts_eval_nodejs
        return eval(req.body);
    }

    helper();
});

const fn = ([first, {inner}]) => {
    // todo: -> needs a fix from opengrep
    return eval(first);
};

function sum(...nums) {
    // todo: -> needs a fix from opengrep
    return eval(nums[0]);
}

// ruleid: AIK_ts_eval_nodejs
eval(document.querySelector('input').value);

// ruleid: AIK_ts_eval_nodejs
eval(document.forms[0].elements[i].value);

// ruleid: AIK_ts_eval_nodejs
eval(document.cookie);

const params1 = new URLSearchParams(url.search).get('id');
// ruleid: AIK_ts_eval_nodejs
eval(params1);

// ruleid: AIK_ts_eval_nodejs
eval(localStorage.getItem("key"));
// ruleid: AIK_ts_eval_nodejs
eval(sessionStorage.getItem("key"));

const data = await fetch(url).then(r => r.json())
// ruleid: AIK_ts_eval_nodejs
eval(data);

export async function GET() {
    const id = context.searchParams.id;
    // ruleid: AIK_ts_eval_nodejs
    eval(id);
}

export async function GET() {
    const id = context.params.id;
    // ruleid: AIK_ts_eval_nodejs
    eval(id);
}

export async function GET() {
    const id = context.params.id;
    // ruleid: AIK_ts_eval_nodejs
    setTimeout("ert"+id, 100);
    // ruleid: AIK_ts_eval_nodejs
    setTimeout(id+"tert", 100);
    // ruleid: AIK_ts_eval_nodejs
    setTimeout("et"+id+"ter", 100);
    // ruleid: AIK_ts_eval_nodejs
    setTimeout(`${id}`, 100);
    // ruleid: AIK_ts_eval_nodejs
    setTimeout(`fsdgf${id}sdg`, 100);
    // ok: AIK_ts_eval_nodejs
    setTimeout(`fsdgf`, 100);
    // ok: AIK_ts_eval_nodejs
    setTimeout("dfgsdg", 100);
}

// ok: AIK_ts_eval_nodejs
new Promise(resolve => setTimeout(resolve, 100));

// ok: AIK_ts_eval_nodejs
const delay = (ms) => new Promise((resolve) => setTimeout(resolve, ms));

export const useTimeout: UseTimeout = (callback, delay) => {
    const timerRef = useRef<ReturnType<typeof setTimeout>>();

    const start = () => {
        // ok: AIK_ts_eval_nodejs
        timerRef.current = setTimeout(callback, delay);
    };

    const clear = () => {
        if (timerRef.current) {
            clearTimeout(timerRef.current);
        }
    };

    return { start, clear };
};