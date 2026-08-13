VALID={"title":"Monthly Internet","amount":350000,"category":"Bills","expense_date":"2026-08-14","note":"Home internet subscription"}

def test_create_valid(client): assert client.post('/api/expenses',json=VALID).status_code==201
def test_create_shape(client):
    body=client.post('/api/expenses',json=VALID).get_json(); assert body['message']=='Expense created successfully.'; assert set(body['data'])=={'id','title','amount','category','expense_date','note','created_at','updated_at'}
def test_invalid_json(client): assert client.post('/api/expenses',data='bad',content_type='application/json').status_code==400
def test_missing_title(client):
    data={**VALID}; data.pop('title'); response=client.post('/api/expenses',json=data); assert response.status_code==422 and 'title' in response.get_json()['error']['details']
def test_bad_amounts(client):
    for amount in (0,-1,'bad'): assert client.post('/api/expenses',json={**VALID,'amount':amount}).status_code==422
def test_invalid_category(client): assert client.post('/api/expenses',json={**VALID,'category':'Unknown'}).status_code==422
def test_invalid_date(client): assert client.post('/api/expenses',json={**VALID,'expense_date':'2026-02-30'}).status_code==422
def test_list(client,make_expense): make_expense(); response=client.get('/api/expenses'); assert response.status_code==200 and response.get_json()['count']==1
def test_latest_date_first(client,make_expense): make_expense(title='Old',expense_date='2026-01-01'); make_expense(title='New',expense_date='2026-08-01'); assert client.get('/api/expenses').get_json()['data'][0]['title']=='New'
def test_category_filter(client,make_expense): make_expense(); make_expense(title='Bus',category='Transport'); body=client.get('/api/expenses?category=Food').get_json(); assert body['count']==1 and body['data'][0]['category']=='Food'
def test_date_from(client,make_expense): make_expense(expense_date='2026-07-01'); make_expense(expense_date='2026-08-01'); assert client.get('/api/expenses?date_from=2026-08-01').get_json()['count']==1
def test_date_to(client,make_expense): make_expense(expense_date='2026-07-01'); make_expense(expense_date='2026-08-01'); assert client.get('/api/expenses?date_to=2026-07-31').get_json()['count']==1
def test_combined_filters(client,make_expense): make_expense(); make_expense(category='Bills'); make_expense(expense_date='2026-07-01'); assert client.get('/api/expenses?category=Food&date_from=2026-08-01&date_to=2026-08-31').get_json()['count']==1
def test_invalid_filters(client): assert client.get('/api/expenses?category=X').status_code==422 and client.get('/api/expenses?date_from=bad').status_code==422 and client.get('/api/expenses?date_from=2026-09-01&date_to=2026-08-01').status_code==422
def test_detail(client,make_expense): item=make_expense(); assert client.get(f"/api/expenses/{item['id']}").get_json()['data']['title']=='Lunch'
def test_detail_missing(client): assert client.get('/api/expenses/999').status_code==404
def test_partial_update(client,make_expense): item=make_expense(); response=client.patch(f"/api/expenses/{item['id']}",json={'title':'Dinner'}); assert response.status_code==200 and response.get_json()['data']['title']=='Dinner'
def test_invalid_update(client,make_expense):
    item=make_expense(); assert client.patch(f"/api/expenses/{item['id']}",json={'amount':0}).status_code==422; assert client.patch(f"/api/expenses/{item['id']}",json={'id':8}).status_code==422; assert client.patch(f"/api/expenses/{item['id']}",json={}).status_code==422
def test_update_missing(client): assert client.patch('/api/expenses/999',json={'title':'X'}).status_code==404
def test_delete(client,make_expense): item=make_expense(); assert client.delete(f"/api/expenses/{item['id']}").status_code==200; assert client.get(f"/api/expenses/{item['id']}").status_code==404
def test_delete_missing(client): assert client.delete('/api/expenses/999').status_code==404
def test_unknown_route_json(client): response=client.get('/missing'); assert response.status_code==404 and response.is_json
def test_wrong_method_json(client): response=client.put('/api/expenses'); assert response.status_code==405 and response.is_json
