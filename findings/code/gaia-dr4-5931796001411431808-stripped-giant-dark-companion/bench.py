from q import q
from astropy.coordinates import SkyCoord
import astropy.units as u
objs={'A0620-00':'06h22m44.54s -00d20m44.7s','V723Mon':'06h26m58.6s -05d53m22s','2MASSJ0521+4359':'05h21m56.58s +43d59m22.0s',
'J1527+3536':'15h27m48.48s +35d36m57.2s','V404Cyg':'20h24m03.82s +33d52m01.9s','CenX-4':'14h58m21.94s -31d40m08.4s',
'XTEJ1118+480':'11h18m10.79s +48d02m12.3s','GROJ1655-40':'16h54m00.14s -39d50m44.9s','V4641Sgr':'18h19m21.63s -25d24m25.8s',
'J2354+3356':'23h54m56.76s +33d56m25.7s','GS2000+25':'20h02m49.58s +25d14m11.3s','NovaMus91':'11h26m26.6s -68d40m32s',
'J0802(Jayasinghe giraffe)':'08h02m01s -00d00m00s'}
for k,v in objs.items():
    c=SkyCoord(v); 
    try:
        t=q(f"select g.source_id, g.phot_g_mean_mag, g.rv_nb_transits, v.period, v.mod_min_mass_ratio, v.mod_min_mass_ratio_three_sigma, DISTANCE(POINT(g.ra,g.dec),POINT({c.ra.deg},{c.dec.deg}))*3600 as sep from gaiadr4.gaia_source g left join gaiadr4.vari_compact_companion v using (source_id) where 1=CONTAINS(POINT(g.ra,g.dec),CIRCLE({c.ra.deg},{c.dec.deg},3/3600.)) order by sep")
        print(k, len(t)); 
        for r in t[:2]: print('   ',list(r))
    except Exception as e: print(k,'ERR',e)
