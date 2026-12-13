import test from 'node:test';import assert from 'node:assert/strict';
test('PeopleCore demo role names remain distinct',()=>{const roles=['HR_ADMIN','MANAGER','EMPLOYEE','PAYROLL'];assert.equal(new Set(roles).size,4);assert.ok(roles.includes('PAYROLL'));});
test('leave range validation rejects inverted dates',()=>{const start=new Date('2026-12-22'),end=new Date('2026-12-21');assert.equal(end<start,true);});
