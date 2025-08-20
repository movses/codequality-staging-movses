import { useRouter } from 'next/router';

const router = useRouter();


function some(req, res, any) {
  // ruleid: eval_nodejs
  eval(req.query.test);
}