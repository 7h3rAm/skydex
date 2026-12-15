import pyvo,sys
s=pyvo.dal.TAPService('https://gea.esac.esa.int/tap-server/tap')
def q(adql, sync=True):
    if sync: return s.search(adql).to_table()
    j=s.submit_job(adql); j.run(); j.wait(timeout=900); j.raise_if_error(); return j.fetch_result().to_table()
if __name__=='__main__':
    t=q(sys.argv[1], sync=len(sys.argv)<3); t.pprint(max_lines=100,max_width=250)
