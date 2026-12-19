"""HomeLab Command Center — local desktop inventory. Python 3.10+, standard library."""
from pathlib import Path
import sqlite3
try:
    import tkinter as tk
    from tkinter import ttk, messagebox
except ImportError:  # Database tests also run on headless Python installations.
    tk = ttk = messagebox = None
from datetime import datetime
import argparse
import math
BASE = Path(__file__).resolve().parent
TABLES = ['operating_systems','vlans','physical_hosts','virtual_machines','lab_users','services','vm_services','host_services','backups','maintenance_records']
VIEWS = {'VM inventory':'vw_vm_inventory','Physical hosts':'vw_host_inventory','VM services':'vw_vm_services','Host services':'vw_host_services','Backup history':'vw_backup_health','Maintenance':'vw_maintenance_history','VLAN utilization':'vw_vlan_utilization','Host / VM detail':'vw_vm_inventory'}
FILTERS = {'VM inventory':('VM status','vm_status'), 'VM services':('Service name','service_name'), 'Backup history':('Backup result','backup_status'), 'Host / VM detail':('Physical host','hostname')}
ENUMS = {'operational_status':['Online','Offline','Maintenance','Retired'],'vm_status':['Running','Stopped','Paused','Offline','Maintenance','Retired'],'access_role':['Administrator','Operator','Read Only'],'account_status':['Active','Disabled'],'transport_protocol':['TCP','UDP'],'service_status':['Running','Stopped'],'backup_type':['Full','Incremental'],'backup_status':['Success','Failed'],'outcome':['Completed','Pending','Failed']}

def connect(path):
    """Open only an inventory database; initialize a new database atomically."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    db = sqlite3.connect(path)
    try:
        db.row_factory = sqlite3.Row
        db.execute('PRAGMA foreign_keys=ON')
        objects = {(r['type'], r['name']) for r in db.execute(
            "SELECT type, name FROM sqlite_master WHERE type IN ('table', 'view') "
            "AND name NOT LIKE 'sqlite_%'")}
        if not objects:
            seed = (BASE / 'sql/sqlite_create_seed_reports.sql').read_text(encoding='utf-8')
            db.executescript('BEGIN IMMEDIATE;\n' + seed + '\nCOMMIT;')
        else:
            required = {('table', t) for t in TABLES} | {('view', v) for v in VIEWS.values()}
            if not required.issubset(objects):
                raise ValueError('Database does not contain the expected inventory schema')
        return db
    except Exception:
        db.rollback()
        db.close()
        raise

def columns(db, table):
    if table not in TABLES: raise ValueError('Invalid table')
    return db.execute(f'PRAGMA table_info({table})').fetchall()

def convert(value, col):
    val=value.strip(); typ=col['type'].upper()
    if not val:
        if col['notnull'] or col['pk']: raise ValueError(f"{col['name']} is required")
        return None
    if typ.startswith('INT'): return int(val)
    if typ.startswith('DECIMAL'):
        number = float(val)
        if not math.isfinite(number):
            raise ValueError(f"{col['name']} must be a finite number")
        return number
    if typ.startswith('VARCHAR'):
        maxlen=int(typ.split('(')[1].split(')')[0])
        if len(val)>maxlen: raise ValueError(f"{col['name']} must be at most {maxlen} characters")
    if typ=='DATETIME': return datetime.strptime(val,'%Y-%m-%d %H:%M:%S').strftime('%Y-%m-%d %H:%M:%S')
    return val

def save_record(db, table, values, old=None):
    cols=columns(db,table); names=[c['name'] for c in cols]; pks=[c['name'] for c in cols if c['pk']]
    parsed=[convert(str(values.get(n,'') if values.get(n) is not None else ''),c) for n,c in zip(names,cols)]
    with db:
        if old is None:
            db.execute(f"INSERT INTO {table} ({','.join(names)}) VALUES ({','.join('?' for _ in names)})",parsed)
        else:
            if any(parsed[names.index(k)]!=old[k] for k in pks): raise ValueError('Primary keys cannot be changed')
            editable=[n for n in names if n not in pks]
            cur = db.execute(f"UPDATE {table} SET {','.join(n+'=?' for n in editable)} WHERE {' AND '.join(k+'=?' for k in pks)}",[parsed[names.index(n)] for n in editable]+[old[k] for k in pks])
            if cur.rowcount != 1: raise ValueError('Record no longer exists')

def delete_record(db, table, row):
    keys=[c['name'] for c in columns(db,table) if c['pk']]
    with db:
        cur=db.execute(f"DELETE FROM {table} WHERE {' AND '.join(k+'=?' for k in keys)}",[row[k] for k in keys])
        if cur.rowcount!=1: raise ValueError('Record no longer exists')

def report_rows(db, title, criterion=None):
    source=VIEWS[title]
    sql=f'SELECT * FROM {source}'
    if title in FILTERS and criterion is not None:
        sql+=f' WHERE {FILTERS[title][1]} = ?'
        return db.execute(sql,(criterion,))
    return db.execute(sql)

def filter_values(db,title):
    if title=='Host / VM detail':
        return [r[0] for r in db.execute('SELECT hostname FROM physical_hosts ORDER BY hostname')]
    col=FILTERS[title][1]
    return [r[0] for r in db.execute(f'SELECT DISTINCT {col} FROM {VIEWS[title]} WHERE {col} IS NOT NULL ORDER BY {col}')]

class App:
    def __init__(self, root, db):
        self.root,self.db=root,db; self.current='VM inventory'; self.table_mode=False; self.rows=[]
        root.title('HomeLab Command Center'); root.geometry('1280x760'); root.minsize(920,580); root.configure(bg='#edf1f5')
        style=ttk.Style(root); style.theme_use('clam'); style.configure('Treeview',font=('Arial',10),rowheight=31,background='#ffffff',fieldbackground='#ffffff',foreground='#1e293b'); style.configure('Treeview.Heading',font=('Arial',10,'bold'),background='#dce6ef',foreground='#172b40',padding=7); style.configure('TButton',font=('Arial',10),padding=6); style.configure('TCombobox',padding=5)
        header=tk.Frame(root,bg='#112d46',padx=24,pady=16); header.pack(fill='x'); tk.Label(header,text='HomeLab Command Center',font=('Arial',23,'bold'),fg='white',bg='#112d46').pack(anchor='w'); tk.Label(header,text='Infrastructure inventory  |  Local demo  |  Michael McShane',font=('Arial',11),fg='#c9d9e9',bg='#112d46').pack(anchor='w',pady=(4,0))
        self.stats=tk.Label(root,bg='#dce6ef',fg='#203a52',font=('Arial',12,'bold'),padx=24,pady=11,anchor='w'); self.stats.pack(fill='x')
        body=tk.Frame(root,bg='#edf1f5'); body.pack(fill='both',expand=True,padx=16,pady=14)
        nav=tk.Frame(body,bg='#ffffff',padx=12,pady=12,width=205); nav.pack(side='left',fill='y'); tk.Label(nav,text='REPORTS',font=('Arial',10,'bold'),fg='#52687d',bg='white').pack(anchor='w',pady=(0,5))
        for title in VIEWS: ttk.Button(nav,text=title,command=lambda t=title:self.show(t,False)).pack(fill='x',pady=2)
        tk.Label(nav,text='MANAGE RECORDS',font=('Arial',10,'bold'),fg='#52687d',bg='white').pack(anchor='w',pady=(15,5)); self.table_select=ttk.Combobox(nav,values=TABLES,state='readonly',width=22); self.table_select.set('virtual_machines'); self.table_select.pack(fill='x'); self.table_select.bind('<<ComboboxSelected>>',lambda e:self.show(self.table_select.get(),True)); ttk.Button(nav,text='Open table',command=lambda:self.show(self.table_select.get(),True)).pack(fill='x',pady=5)
        main=tk.Frame(body,bg='white',padx=16,pady=12); main.pack(side='left',fill='both',expand=True,padx=(12,0)); self.title=tk.Label(main,font=('Arial',19,'bold'),bg='white',fg='#112d46'); self.title.pack(anchor='w'); self.desc=tk.Label(main,bg='white',fg='#52687d',font=('Arial',10),anchor='w'); self.desc.pack(fill='x',pady=(4,10))
        controls=tk.Frame(main,bg='white'); controls.pack(fill='x',pady=(0,12)); tk.Label(controls,text='Search:',bg='white',font=('Arial',10)).pack(side='left'); self.search=tk.StringVar(); entry=ttk.Entry(controls,textvariable=self.search,width=30); entry.pack(side='left',padx=8); self.search.trace_add('write',lambda *_:self.refresh()); ttk.Button(controls,text='Clear',command=lambda:self.search.set('')).pack(side='left'); self.add=ttk.Button(controls,text='Add record',command=lambda:self.form(False)); self.edit=ttk.Button(controls,text='Edit selected',command=lambda:self.form(True)); self.delete=ttk.Button(controls,text='Delete selected',command=self.remove); self.delete.pack(side='right',padx=3); self.edit.pack(side='right',padx=3); self.add.pack(side='right',padx=3)
        self.filterbar=tk.Frame(main,bg='white'); self.filterbar.pack(fill='x',pady=(0,8)); self.filterlabel=tk.Label(self.filterbar,bg='white',font=('Arial',10)); self.filterlabel.pack(side='left'); self.criterion=tk.StringVar(); self.filterbox=ttk.Combobox(self.filterbar,textvariable=self.criterion,state='readonly',width=29); self.filterbox.pack(side='left',padx=8); self.filterbox.bind('<<ComboboxSelected>>',lambda e:self.refresh()); self.master=tk.Label(main,bg='#e7eff7',fg='#112d46',font=('Arial',11),anchor='w',justify='left',padx=10,pady=8); self.master.pack(fill='x',pady=(0,8))
        wrap=tk.Frame(main,bg='white'); wrap.pack(fill='both',expand=True); self.tree=ttk.Treeview(wrap,show='headings',selectmode='browse'); sy=ttk.Scrollbar(wrap,orient='vertical',command=self.tree.yview); sx=ttk.Scrollbar(wrap,orient='horizontal',command=self.tree.xview); self.tree.configure(yscrollcommand=sy.set,xscrollcommand=sx.set); self.tree.grid(row=0,column=0,sticky='nsew'); sy.grid(row=0,column=1,sticky='ns'); sx.grid(row=1,column=0,sticky='ew'); wrap.rowconfigure(0,weight=1); wrap.columnconfigure(0,weight=1); self.tree.tag_configure('alt',background='#f0f5f9'); self.tree.bind('<Double-1>',lambda e:self.form(True) if self.table_mode else None)
        self.count=tk.Label(main,bg='white',fg='#52687d',font=('Arial',10),anchor='w'); self.count.pack(fill='x',pady=(9,0)); tk.Label(root,text='Illustrative sample records  •  Local SQLite database  •  No connection to live infrastructure',bg='#112d46',fg='white',font=('Arial',10),pady=8).pack(fill='x',side='bottom')
        self.show('VM inventory',False)
    def show(self,title,mode):
        self.current,self.table_mode=title,mode
        self.title.config(text=title.replace('_',' ').title() if mode else title)
        self.desc.config(text='Add, edit or delete documentation records; primary keys are immutable.' if mode else 'Select a host to see its details and associated VMs.' if title=='Host / VM detail' else 'Relational SQL view • search across every displayed column.')
        for b in (self.add,self.edit,self.delete): b.config(state='normal' if mode else 'disabled')
        if not mode and title in FILTERS:
            self.filterbar.pack(fill='x',pady=(0,8),before=self.master if self.master.winfo_manager() else self.tree.master)
            self.filterlabel.config(text=FILTERS[title][0]+':')
            choices=filter_values(self.db,title)
            self.filterbox.config(values=(choices if title=='Host / VM detail' else ['(All)']+choices))
            self.criterion.set((choices[0] if choices else '') if title=='Host / VM detail' else '(All)')
        else:
            self.filterbar.pack_forget(); self.criterion.set('')
        self.search.set(''); self.refresh()
    def refresh(self):
        source=self.current if self.table_mode else VIEWS[self.current]
        criterion=self.criterion.get() if not self.table_mode and self.current in FILTERS else None
        criterion=None if criterion=='(All)' else criterion
        if not self.table_mode and self.current=='Host / VM detail':
            host=self.db.execute('SELECT * FROM vw_host_inventory WHERE hostname=?',(criterion,)).fetchone()
            self.master.config(text=(f"HOST: {host['hostname']}  |  {host['device_type']}  |  {host['os_name']} {host['os_version']}  |  VLAN {host['vlan_number']}  |  {host['operational_status']}\nDETAIL: virtual machines on the selected physical host" if host else 'No physical host selected.'))
            self.master.pack(fill='x',pady=(0,8),before=self.tree.master)
        else: self.master.pack_forget()
        cursor=self.db.execute(f'SELECT * FROM {source}') if self.table_mode else report_rows(self.db,self.current,criterion)
        names=[d[0] for d in cursor.description]; allrows=cursor.fetchall(); q=self.search.get().strip().casefold(); self.rows=[r for r in allrows if not q or q in ' '.join(str(v or '') for v in r).casefold()]; self.tree.delete(*self.tree.get_children()); self.tree.config(columns=names)
        for i,n in enumerate(names):
            self.tree.heading(n,text=n.replace('_',' ').title()); maxlen=max([len(n)]+[len(str(r[n] or '')) for r in self.rows]); width=min(255,max(90,maxlen*8+22)); self.tree.column(n,width=width,minwidth=65,stretch=True)
        for i,r in enumerate(self.rows): self.tree.insert('','end',iid=str(i),values=['—' if v is None else v for v in r],tags=('alt',) if i%2 else ())
        self.count.config(text=f'{len(self.rows)} of {len(allrows)} records shown   |   {source}'); self.stats.config(text='    •    '.join(f"{self.db.execute('SELECT COUNT(*) FROM '+t).fetchone()[0]} {label}" for t,label in [('physical_hosts','hosts'),('virtual_machines','VMs'),('vm_services','VM service assignments'),('backups','backups'),('maintenance_records','maintenance records')]))
    def remove(self):
        if not self.table_mode: return
        selection=self.tree.selection()
        if not selection: messagebox.showinfo('Select a record','Select a row to delete.',parent=self.root); return
        row=self.rows[int(selection[0])]; table=self.current
        identity=', '.join(f"{c['name']}={row[c['name']]}" for c in columns(self.db,table) if c['pk'])
        if not messagebox.askyesno('Confirm deletion',f'Delete {table} record ({identity})? This cannot be undone.',parent=self.root): return
        try: delete_record(self.db,table,row); self.refresh(); messagebox.showinfo('Record deleted','The selected record was deleted.',parent=self.root)
        except (ValueError,sqlite3.Error) as exc: messagebox.showerror('Record not deleted',f'{exc}\nReferenced records must be removed or reassigned first.',parent=self.root)
    def form(self,editing):
        if not self.table_mode:return
        selection=self.tree.selection(); old=self.rows[int(selection[0])] if editing and selection else None
        if editing and old is None: messagebox.showinfo('Select a record','Select a row to edit.'); return
        table=self.current; dlg=tk.Toplevel(self.root); dlg.title(('Edit ' if editing else 'Add ')+table); dlg.transient(self.root); dlg.grab_set(); frame=ttk.Frame(dlg,padding=18); frame.pack(fill='both',expand=True); ttk.Label(frame,text='Enter values • blank = NULL when optional',font=('Arial',12,'bold')).grid(row=0,columnspan=2,sticky='w',pady=(0,10)); vars={}
        for i,c in enumerate(columns(self.db,table),1):
            name=c['name']; val=old[name] if old is not None else ''; v=tk.StringVar(value='' if val is None else str(val)); vars[name]=v; ttk.Label(frame,text=name+(' *' if c['notnull'] or c['pk'] else '')).grid(row=i,column=0,sticky='w',pady=3,padx=(0,12)); w=ttk.Combobox(frame,textvariable=v,values=ENUMS[name],state='readonly',width=38) if name in ENUMS else ttk.Entry(frame,textvariable=v,width=41); w.grid(row=i,column=1,sticky='ew',pady=3); 
            if editing and c['pk']: w.configure(state='disabled')
        ttk.Label(frame,text='Dates: YYYY-MM-DD HH:MM:SS | Foreign keys: existing numeric IDs').grid(row=len(vars)+1,columnspan=2,sticky='w',pady=8)
        def commit():
            try: save_record(self.db,table,{k:v.get() for k,v in vars.items()},old); dlg.destroy(); self.refresh()
            except (ValueError,sqlite3.Error) as exc: messagebox.showerror('Record not saved',str(exc),parent=dlg)
        ttk.Button(frame,text='Save record',command=commit).grid(row=len(vars)+2,column=1,sticky='e'); ttk.Button(frame,text='Cancel',command=dlg.destroy).grid(row=len(vars)+2,column=0,sticky='w')

if __name__=='__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--db', type=Path, default=BASE/'data/homelab.sqlite3')
    args = parser.parse_args()
    if tk is None:
        parser.exit(1, 'Tkinter is required to launch the desktop interface.\n')
    try:
        db = connect(args.db)
    except (OSError, ValueError, sqlite3.Error) as exc:
        parser.exit(1, f'Unable to open inventory database: {exc}\n')
    try:
        root = tk.Tk()
        App(root, db)
        root.mainloop()
    finally:
        db.close()
