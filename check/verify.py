"""Numbers shown on the dashboard against separate SQL on the CSV. Run from the repository folder: python check/verify.py (needs duckdb)."""
import duckdb
c=duckdb.connect(); c.execute("create table h as select *, (Attrition::varchar in ('Yes','true'))::int l, (OverTime::varchar in ('Yes','true')) o from 'data/IBM_HR_Employee_Attrition_cleaned.csv'")
R="round(100.0*sum(l)/count(*)+1e-9,1)"; ok=bad=0
def ck(n,sql,shown):
    global ok,bad
    got=[float(x) for r in c.execute(sql).fetchall() for x in r]
    assert len(got)==len(shown),(n,got)
    for g,w in zip(got,shown):
        if abs(g-w)<=0.051 if abs(w)<1000 else abs(g-w)<=0.51: ok+=1
        else: bad+=1; print('MISMATCH',n,g,w)
Y="case when YearsAtCompany<2 then 1 when YearsAtCompany<5 then 2 when YearsAtCompany<10 then 3 else 4 end"; P="case when MonthlyIncome<3000 then 1 when MonthlyIncome<5000 then 2 when MonthlyIncome<10000 then 3 else 4 end"
def hr(tag,w,tot,dept,role,ot,yr,pay):
    ck(tag+' total',f"select {R},sum(l),count(*) from h {w}",tot)
    if dept: ck('dept',f"select {R} from h group by Department order by 1 desc",dept)
    ck(tag+' role',f"select {R} from h {w} group by JobRole order by 1 desc",role); ck(tag+' ot',f"select {R} from h {w} group by o order by o desc",ot)
    ck(tag+' years',f"select {R} from h {w} group by {Y} order by {Y}",yr); ck(tag+' pay',f"select {R} from h {w} group by {P} order by {P}",pay)
hr('all','',[16.1,237,1470],[20.6,19.0,13.8],[39.8,23.9,23.1,17.5,16.1,6.9,6.9,4.9,2.5],[30.5,10.4],[34.9,18.1,11.1,10.4],[28.6,14.1,11.1,8.9])
hr('sales',"where Department='Sales'",[20.6,92,446],None,[39.8,17.5,5.4],[37.5,13.8],[39.3,27.9,14.4,13.2],[41.2,16.1,17.2,17.1])
hr('hr',"where Department='Human Resources'",[19.0,12,63],None,[23.1,0.0],[29.4,15.2],[80.0,25.0,8.7,6.7],[38.5,0.0,7.1,7.7])
for f,v in dict(JobSatisfaction=[22.8,16.4,16.5,11.3],EnvironmentSatisfaction=[25.4,15.0,13.7,13.5],JobInvolvement=[33.7,18.9,14.4,9.0],WorkLifeBalance=[31.3,16.9,14.2,17.6],).items(): ck(f,f"select {R} from h group by {f} order by {f}",v)
ck('travel',f"select {R} from h group by BusinessTravel order by 1 desc",[24.9,15.0,8.0]); ck('home',f"select {R} from h group by MaritalStatus order by 1 desc",[25.5,12.5,10.1])
ck('ot role',f"select round(100.0*sum(l) filter(o)/count(*) filter(o),1), round(100.0*sum(l) filter(not o)/count(*) filter(not o),1) from h group by JobRole order by avg(l) desc",[66.7,28.8,50.0,15.7,38.5,17.9,33.0,11.2,34.0,7.2,10.3,5.7,5.4,7.4,14.8,1.3,4.3,1.8])
ck('gap',"select avg(MonthlyIncome),avg(Age),avg(YearsAtCompany) from h group by l order by l desc",[4787,33.6,5.1,6833,37.6,7.4])
print('match',ok,'mismatch',bad)
