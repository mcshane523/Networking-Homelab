"""Non-destructive tests; uses a new temporary database, never the submitted data."""
from pathlib import Path
from tempfile import TemporaryDirectory
import sqlite3
from app import connect, save_record, delete_record, report_rows, filter_values, TABLES, VIEWS

def expect_rejection(db, sql, args=()):
    try:
        with db: db.execute(sql,args)
    except sqlite3.IntegrityError: return
    raise AssertionError('Invalid record accepted: '+sql)

def main():
    with TemporaryDirectory() as td:
        db=connect(Path(td)/'test.sqlite3')
        expected=[5,2,3,4,3,6,7,3,6,5]
        for t,n in zip(TABLES,expected):
            actual=db.execute(f'SELECT COUNT(*) FROM {t}').fetchone()[0]; assert actual==n; print(f'PASS seed {t}: {actual}')
        for v,n in zip(VIEWS.values(),[4,3,7,3,6,5,2,4]):
            actual=db.execute(f'SELECT COUNT(*) FROM {v}').fetchone()[0]; assert actual==n; print(f'PASS view {v}: {actual}')
        assert db.execute('PRAGMA foreign_key_check').fetchall()==[]; print('PASS foreign-key check')
        assert db.execute("SELECT COUNT(*) FROM vw_vm_services WHERE service_name='DNS'").fetchone()[0]==2
        assert db.execute("SELECT COUNT(*) FROM vw_vm_services WHERE vm_name='DEMO-DC'").fetchone()[0]==2; print('PASS many-to-many in both directions')
        expect_rejection(db,"INSERT INTO services VALUES (NULL,'Null ID','Invalid')"); print('PASS null primary key rejected')
        expect_rejection(db,"INSERT INTO vm_services VALUES (999,1,53,'UDP','Running')"); print('PASS orphan FK rejected')
        expect_rejection(db,"INSERT INTO vm_services VALUES (1,1,53,'UDP','Running')"); print('PASS duplicate composite PK rejected')
        expect_rejection(db,"INSERT INTO vm_services VALUES (2,1,70000,'UDP','Running')"); print('PASS invalid port rejected')
        expect_rejection(db,"INSERT INTO maintenance_records VALUES (99,1,1,1,'2026-12-10 12:00:00','Test','Completed')"); print('PASS mutually exclusive maintenance target')
        expect_rejection(db,"UPDATE virtual_machines SET memory_gb=-1 WHERE vm_id=1"); print('PASS resource constraint')
        save_record(db,'services',{'service_id':'99','service_name':'Test service','description':'Test record'})
        row=db.execute('SELECT * FROM services WHERE service_id=99').fetchone(); assert row['service_name']=='Test service'; print('PASS create using application save function')
        save_record(db,'services',{'service_id':'99','service_name':'Test service','description':'Edited record'},row)
        assert db.execute('SELECT description FROM services WHERE service_id=99').fetchone()[0]=='Edited record'; print('PASS update using application save function')
        db.close(); db=connect(Path(td)/'test.sqlite3'); assert db.execute('SELECT description FROM services WHERE service_id=99').fetchone()[0]=='Edited record'; print('PASS persistence after reopen')
        assert len(report_rows(db,'VM inventory','Stopped').fetchall())==1
        assert len(report_rows(db,'VM services','DNS').fetchall())==2
        assert len(report_rows(db,'Backup history','Failed').fetchall())==1
        assert len(report_rows(db,'Host / VM detail','demo-pve-a').fetchall())==2
        assert 'demo-firewall' in filter_values(db,'Host / VM detail') and len(report_rows(db,'Host / VM detail','demo-firewall').fetchall())==0
        print('PASS three parameterized filters and master-detail including empty host')
        row=db.execute('SELECT * FROM services WHERE service_id=99').fetchone(); delete_record(db,'services',row)
        assert not db.execute('SELECT * FROM services WHERE service_id=99').fetchone(); print('PASS delete using application function')
        try: delete_record(db,'services',db.execute('SELECT * FROM services WHERE service_id=1').fetchone())
        except sqlite3.IntegrityError: print('PASS referenced service deletion rejected')
        else: raise AssertionError('Referenced service deleted')
        # Negative application boundary tests use only disposable data.
        for name in ("NaN", "Infinity", "-Infinity"):
            from app import convert
            try: convert(name, {'name':'memory_gb','type':'DECIMAL(6,1)','notnull':1,'pk':0})
            except ValueError: pass
            else: raise AssertionError('Nonfinite number accepted')
        print('PASS nonfinite decimal input rejected')
        try: save_record(db,'services',{'service_id':'99','service_name':'Test service','description':'Stale update'},row)
        except ValueError: pass
        else: raise AssertionError('Stale update accepted')
        print('PASS stale record update rejected')
        payload = "DNS' OR 1=1 --"
        assert report_rows(db,'VM services',payload).fetchall() == []
        print('PASS SQL-like filter treated as literal')
        try: save_record(db,'services; DROP TABLE services',{})
        except ValueError: pass
        else: raise AssertionError('Untrusted table accepted')
        print('PASS unknown SQL identifier rejected')
        assert db.execute('PRAGMA integrity_check').fetchone()[0]=='ok'; print('PASS integrity check'); db.close()
        unrelated = Path(td)/'unrelated.sqlite3'
        with sqlite3.connect(unrelated) as other:
            other.execute('CREATE TABLE unrelated (id INT)')
        try: connect(unrelated)
        except ValueError: pass
        else: raise AssertionError('Unrelated database accepted')
        with sqlite3.connect(unrelated) as other:
            assert other.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()==[('unrelated',)]
        print('PASS unrelated database rejected without schema changes')
    print('ALL TESTS PASSED')
if __name__=='__main__': main()
