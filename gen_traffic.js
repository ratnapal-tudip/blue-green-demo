import http from 'k6/http';
import { sleep, check } from 'k6';

export const options = {
  vus: 50,            // number of virtual users
  duration: '2m',    // test duration
};

export default function () {
  const res = http.get('http://localhost:80');

  check(res, {
    'status is 200': (r) => r.status === 200,
  });

  sleep(1); // wait 1 second between requests
}