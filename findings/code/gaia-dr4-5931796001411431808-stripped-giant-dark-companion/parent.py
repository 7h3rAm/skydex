from q import q
adql="""select v.source_id, v.period, v.period_error, v.mod_min_mass_ratio as mmmr, v.mod_min_mass_ratio_one_sigma as mmmr1, v.mod_min_mass_ratio_three_sigma as mmmr3, v.alpha, v.harmonic_model_params_g,
 g.ra, g.dec, g.l, g.b, g.phot_g_mean_mag, g.bp_rp, g.parallax, g.parallax_error, g.ruwe, g.ipd_frac_multi_peak, g.ipd_frac_odd_win, g.teff, g.logg, g.radial_velocity, g.rv_nb_transits, g.rv_assumed_sb2, g.phot_variable_best_class,
 r.rv_amplitude_robust, r.rv_std_dev_robust, r.rv_mean_of_errors_robust, r.rv_chisq_pvalue, r.rv_nb_stat_transits_robust, r.rv_template_teff, r.rv_template_vsini, r.rv_renormalised_gof,
 a.mass_flame, a.radius_flame, a.teff_gspphot, a.logg_gspphot, a.radius_gspphot, a.mass_gspphot
 from gaiadr4.vari_compact_companion as v join gaiadr4.gaia_source as g using (source_id)
 left join gaiadr4.all_source_rvs as r using (source_id)
 left join gaiadr4.ap_xp as a using (source_id)
 where v.mod_min_mass_ratio_three_sigma > 0.5"""
t=q(adql, sync=False); t.write('parent_vcc_mmmr3gt0p5.ecsv',overwrite=True); print(len(t))
