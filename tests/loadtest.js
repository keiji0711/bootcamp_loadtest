import http from 'k6/http';
import { sleep, check } from 'k6';

export const options = {
  vus: 100, // 100 virtual users
  duration: '30s',
};

export default function () {
  let loginRes = http.post('http://127.0.0.1:5000/api/login', JSON.stringify({
    email: 'test@test.com',
    password: '1234',
  }), { headers: { 'Content-Type': 'application/json' } });

  check(loginRes, { 'login status was 200': (r) => r.status === 200 });

  let postRes = http.post('http://127.0.0.1:5000/api/posts', JSON.stringify({
    content: 'Hello from k6!',
  }), { headers: { 'Content-Type': 'application/json' } });

  check(postRes, { 'post created': (r) => r.status === 201 });

  sleep(1);
}
