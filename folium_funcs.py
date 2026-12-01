"""مولّد تلقائياً — مكتبة folium لـ APL.

الخرائط.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية folium، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FOLIUM_FUNCS = {
    "فوليوم_بلوجينس_انتباث_انت_مسار": "folium.plugins.antpath.AntPath",
    "فوليوم_بلوجينس_باتيرن_ستريب_باتيرن": "folium.plugins.pattern.StripePattern",
    "فوليوم_بلوجينس_باتيرن_ستريب_باتيرن_ريندير": "folium.plugins.pattern.StripePattern.render",
    "فوليوم_بلوجينس_باتيرن_سيركل_باتيرن": "folium.plugins.pattern.CirclePattern",
    "فوليوم_بلوجينس_باتيرن_سيركل_باتيرن_ريندير": "folium.plugins.pattern.CirclePattern.render",
    "فوليوم_بلوجينس_بوت_ماركير_بوت_ماركير": "folium.plugins.boat_marker.BoatMarker",
    "فوليوم_بلوجينس_بوليلين_مزخرف_بولي_سطر_مزخرف": "folium.plugins.polyline_decorator.PolyLineDecorator",
    "فوليوم_بلوجينس_بوليلين_نص_مسار_بولي_سطر_نص_مسار": "folium.plugins.polyline_text_path.PolyLineTextPath",
    "فوليوم_بلوجينس_بوليلين_وفسيت_بولي_سطر_وفسيت": "folium.plugins.polyline_offset.PolyLineOffset",
    "فوليوم_بلوجينس_بيوتيفي_يكون_بيوتيفي_يكون": "folium.plugins.beautify_icon.BeautifyIcon",
    "فوليوم_بلوجينس_تاج_صفّي_بوتون_تاج_صفّي_بوتون": "folium.plugins.tag_filter_button.TagFilterButton",
    "فوليوم_بلوجينس_تريليركونترول_تري_لير_كونترول": "folium.plugins.treelayercontrol.TreeLayerControl",
    "فوليوم_بلوجينس_تيرميناتور_تيرميناتور": "folium.plugins.terminator.Terminator",
    "فوليوم_بلوجينس_تيميستامبيد_جيو_جسون_تيميستامبيد_جيو_جسون": "folium.plugins.timestamped_geo_json.TimestampedGeoJson",
    "فوليوم_بلوجينس_تيميستامبيد_جيو_جسون_تيميستامبيد_جيو_جسون_ريندير": "folium.plugins.timestamped_geo_json.TimestampedGeoJson.render",
    "فوليوم_بلوجينس_تيميستامبيد_ومستيليلير_تيميستامبيد_ومس_تيل_ليرس": "folium.plugins.timestamped_wmstilelayer.TimestampedWmsTileLayers",
    "فوليوم_بلوجينس_تيميلين_تيميلين": "folium.plugins.timeline.Timeline",
    "فوليوم_بلوجينس_تيميلين_تيميلين_سليدير": "folium.plugins.timeline.TimelineSlider",
    "فوليوم_بلوجينس_تيميلين_تيميلين_سليدير_أضف_تيميلينيس": "folium.plugins.timeline.TimelineSlider.add_timelines",
    "فوليوم_بلوجينس_تيميلين_تيميلين_سليدير_ريندير": "folium.plugins.timeline.TimelineSlider.render",
    "فوليوم_بلوجينس_جراوبيدليركونترول_مجمّع_لير_كونترول": "folium.plugins.groupedlayercontrol.GroupedLayerControl",
    "فوليوم_بلوجينس_جيوكودير_جيوكودير": "folium.plugins.geocoder.Geocoder",
    "فوليوم_بلوجينس_جيومان_جيو_مان": "folium.plugins.geoman.GeoMan",
    "فوليوم_بلوجينس_جيومان_جيو_مان_ديسابل_جلوبال_دراج_نمط": "folium.plugins.geoman.GeoMan.disable_global_drag_mode",
    "فوليوم_بلوجينس_جيومان_جيو_مان_ديسابل_جلوبال_روتاتيون_نمط": "folium.plugins.geoman.GeoMan.disable_global_rotation_mode",
    "فوليوم_بلوجينس_جيومان_جيو_مان_ديسابل_جلوبال_ريموفال_نمط": "folium.plugins.geoman.GeoMan.disable_global_removal_mode",
    "فوليوم_بلوجينس_جيومان_جيو_مان_ديسابل_جلوبال_كوت_نمط": "folium.plugins.geoman.GeoMan.disable_global_cut_mode",
    "فوليوم_بلوجينس_جيومان_جيو_مان_ديسابل_جلوبال_يديت_نمط": "folium.plugins.geoman.GeoMan.disable_global_edit_mode",
    "فوليوم_بلوجينس_جيومان_جيو_مان_ديسابل_دراو": "folium.plugins.geoman.GeoMan.disable_draw",
    "فوليوم_بلوجينس_جيومان_جيو_مان_ضبط_جلوبال_خيارات": "folium.plugins.geoman.GeoMan.set_global_options",
    "فوليوم_بلوجينس_جيومان_جيو_مان_ضبط_مسار_خيارات": "folium.plugins.geoman.GeoMan.set_path_options",
    "فوليوم_بلوجينس_جيومان_جيو_مان_ينابل_جلوبال_دراج_نمط": "folium.plugins.geoman.GeoMan.enable_global_drag_mode",
    "فوليوم_بلوجينس_جيومان_جيو_مان_ينابل_جلوبال_روتاتيون_نمط": "folium.plugins.geoman.GeoMan.enable_global_rotation_mode",
    "فوليوم_بلوجينس_جيومان_جيو_مان_ينابل_جلوبال_ريموفال_نمط": "folium.plugins.geoman.GeoMan.enable_global_removal_mode",
    "فوليوم_بلوجينس_جيومان_جيو_مان_ينابل_جلوبال_كوت_نمط": "folium.plugins.geoman.GeoMan.enable_global_cut_mode",
    "فوليوم_بلوجينس_جيومان_جيو_مان_ينابل_جلوبال_يديت_نمط": "folium.plugins.geoman.GeoMan.enable_global_edit_mode",
    "فوليوم_بلوجينس_جيومان_جيو_مان_ينابل_دراو": "folium.plugins.geoman.GeoMan.enable_draw",
    "فوليوم_بلوجينس_دراو_دراو": "folium.plugins.draw.Draw",
    "فوليوم_بلوجينس_دوال_طبّق_دوال_طبّق": "folium.plugins.dual_map.DualMap",
    "فوليوم_بلوجينس_دوال_طبّق_دوال_طبّق_أضف_تشيلد": "folium.plugins.dual_map.DualMap.add_child",
    "فوليوم_بلوجينس_دوال_طبّق_دوال_طبّق_ريندير": "folium.plugins.dual_map.DualMap.render",
    "فوليوم_بلوجينس_دوال_طبّق_دوال_طبّق_عند": "folium.plugins.dual_map.DualMap.on",
    "فوليوم_بلوجينس_دوال_طبّق_دوال_طبّق_فيت_باوندس": "folium.plugins.dual_map.DualMap.fit_bounds",
    "فوليوم_بلوجينس_دوال_طبّق_دوال_طبّق_كيب_ين_فرونت": "folium.plugins.dual_map.DualMap.keep_in_front",
    "فوليوم_بلوجينس_دوال_طبّق_دوال_طبّق_ونك": "folium.plugins.dual_map.DualMap.once",
    "فوليوم_بلوجينس_ريلتيم_ريلتيم": "folium.plugins.realtime.Realtime",
    "فوليوم_بلوجينس_سكرول_زوم_توجلير_سكرول_زوم_توجلير": "folium.plugins.scroll_zoom_toggler.ScrollZoomToggler",
    "فوليوم_بلوجينس_سيد_حسب_سيد_سيد_حسب_سيد_ليرس": "folium.plugins.side_by_side.SideBySideLayers",
    "فوليوم_بلوجينس_سيرتش_سيرتش": "folium.plugins.search.Search",
    "فوليوم_بلوجينس_سيرتش_سيرتش_تيست_بارامس": "folium.plugins.search.Search.test_params",
    "فوليوم_بلوجينس_سيرتش_سيرتش_ريندير": "folium.plugins.search.Search.render",
    "فوليوم_بلوجينس_سيميسيركل_سيمي_سيركل": "folium.plugins.semicircle.SemiCircle",
    "فوليوم_بلوجينس_عشري_يماج_عشري_يماج": "folium.plugins.float_image.FloatImage",
    "فوليوم_بلوجينس_فاست_ماركير_كلوستير_فاست_ماركير_كلوستير": "folium.plugins.fast_marker_cluster.FastMarkerCluster",
    "فوليوم_بلوجينس_فولسكرين_فولسكرين": "folium.plugins.fullscreen.Fullscreen",
    "فوليوم_بلوجينس_فيتور_جمّع_سوب_جمّع_فيتور_جمّع_سوب_جمّع": "folium.plugins.feature_group_sub_group.FeatureGroupSubGroup",
    "فوليوم_بلوجينس_فيكتورجريد_بروتوبوف_فيكتور_جريد_بروتوبوف": "folium.plugins.vectorgrid_protobuf.VectorGridProtobuf",
    "فوليوم_بلوجينس_لوكات_كونترول_لوكات_كونترول": "folium.plugins.locate_control.LocateControl",
    "فوليوم_بلوجينس_ماركير_كلوستير_ماركير_كلوستير": "folium.plugins.marker_cluster.MarkerCluster",
    "فوليوم_بلوجينس_ماوس_بوسيتيون_ماوس_بوسيتيون": "folium.plugins.mouse_position.MousePosition",
    "فوليوم_بلوجينس_ميسور_كونترول_ميسور_كونترول": "folium.plugins.measure_control.MeasureControl",
    "فوليوم_بلوجينس_مينيماب_ميني_طبّق": "folium.plugins.minimap.MiniMap",
    "فوليوم_بلوجينس_هيت_طبّق_هيت_طبّق": "folium.plugins.heat_map.HeatMap",
    "فوليوم_بلوجينس_هيت_طبّق_ويثتيم_هيت_طبّق_ويث_وقت": "folium.plugins.heat_map_withtime.HeatMapWithTime",
    "فوليوم_بلوجينس_وفيرلابينج_ماركير_سبيديرفير_وفيرلابينج_ماركير_سبيديرفير": "folium.plugins.overlapping_marker_spiderfier.OverlappingMarkerSpiderfier",
    "فوليوم_بلوجينس_وفيرلابينج_ماركير_سبيديرفير_وفيرلابينج_ماركير_سبيديرفير_أضف_إلى": "folium.plugins.overlapping_marker_spiderfier.OverlappingMarkerSpiderfier.add_to",
    "فوليوم_بلوجينس_وقت_سليدير_تشوروبليث_وقت_سليدير_تشوروبليث": "folium.plugins.time_slider_choropleth.TimeSliderChoropleth",
    "فوليوم_بلوجينس_ويبجل_يرث_ويب_GL_يرث": "folium.plugins.webgl_earth.WebGLEarth",
    "فوليوم_بلوجينس_ويبجل_يرث_ويب_GL_يرث_تيل_لير": "folium.plugins.webgl_earth.WebGLEarthTileLayer",
    "فوليوم_بلوجينس_ويبجل_يرث_ويب_GL_يرث_ريلتيم": "folium.plugins.webgl_earth.WebGLEarthRealtime",
    "فوليوم_بلوجينس_ويبجل_يرث_ويب_GL_يرث_ماركير": "folium.plugins.webgl_earth.WebGLEarthMarker",
    "فوليوم_بلوجينس_ينكوديد_بولي_سطر_فروم_ينكوديد": "folium.plugins.encoded.PolyLineFromEncoded",
    "فوليوم_بلوجينس_ينكوديد_بوليجون_فروم_ينكوديد": "folium.plugins.encoded.PolygonFromEncoded",
    "فوليوم_تيمبلات_توجافاسكريبت": "folium.template.tojavascript",
    "فوليوم_تيمبلات_تيمبلات": "folium.template.Template",
    "فوليوم_تيمبلات_ينفيرونمينت": "folium.template.Environment",
    "فوليوم_راستير_ليرس_تيل_لير": "folium.raster_layers.TileLayer",
    "فوليوم_راستير_ليرس_فيديو_وفيرلي": "folium.raster_layers.VideoOverlay",
    "فوليوم_راستير_ليرس_ومس_تيل_لير": "folium.raster_layers.WmsTileLayer",
    "فوليوم_راستير_ليرس_يماج_وفيرلي": "folium.raster_layers.ImageOverlay",
    "فوليوم_طبّق_بوبوب": "folium.map.Popup",
    "فوليوم_طبّق_بوبوب_ريندير": "folium.map.Popup.render",
    "فوليوم_طبّق_تولتيب": "folium.map.Tooltip",
    "فوليوم_طبّق_فيت_باوندس": "folium.map.FitBounds",
    "فوليوم_طبّق_فيت_وفيرليس": "folium.map.FitOverlays",
    "فوليوم_طبّق_فيتور_جمّع": "folium.map.FeatureGroup",
    "فوليوم_طبّق_كلاس": "folium.map.Class",
    "فوليوم_طبّق_كلاس_تضمين": "folium.map.Class.include",
    "فوليوم_طبّق_كلاس_ريندير": "folium.map.Class.render",
    "فوليوم_طبّق_كلاس_ينكلوديس": "folium.map.Class.includes",
    "فوليوم_طبّق_كلاسبروبيرتي": "folium.map.classproperty",
    "فوليوم_طبّق_كوستوم_بان": "folium.map.CustomPane",
    "فوليوم_طبّق_لير": "folium.map.Layer",
    "فوليوم_طبّق_لير_جمّع": "folium.map.LayerGroup",
    "فوليوم_طبّق_لير_ريندير": "folium.map.Layer.render",
    "فوليوم_طبّق_لير_كونترول": "folium.map.LayerControl",
    "فوليوم_طبّق_لير_كونترول_ريسيت": "folium.map.LayerControl.reset",
    "فوليوم_طبّق_لير_كونترول_ريندير": "folium.map.LayerControl.render",
    "فوليوم_طبّق_ماركير": "folium.map.Marker",
    "فوليوم_طبّق_ماركير_أضف_تشيلد": "folium.map.Marker.add_child",
    "فوليوم_طبّق_ماركير_ريندير": "folium.map.Marker.render",
    "فوليوم_طبّق_ماركير_ضبط_يكون": "folium.map.Marker.set_icon",
    "فوليوم_طبّق_يفينتيد": "folium.map.Evented",
    "فوليوم_طبّق_يفينتيد_عند": "folium.map.Evented.on",
    "فوليوم_طبّق_يفينتيد_ونك": "folium.map.Evented.once",
    "فوليوم_طبّق_يكون": "folium.map.Icon",
    "فوليوم_فوليوم_جلوبال_سويتشيس": "folium.folium.GlobalSwitches",
    "فوليوم_فوليوم_طبّق": "folium.folium.Map",
    "فوليوم_فوليوم_طبّق_شو_ين_بروسير": "folium.folium.Map.show_in_browser",
    "فوليوم_فوليوم_طبّق_فيت_باوندس": "folium.folium.Map.fit_bounds",
    "فوليوم_فوليوم_طبّق_كيب_ين_فرونت": "folium.folium.Map.keep_in_front",
    "فوليوم_فونت_اويسوم_يكسترا_كلاسيس_فور_يكون": "folium.font_awesome.extra_classes_for_icon",
    "فوليوم_فيتوريس_تشوروبليث": "folium.features.Choropleth",
    "فوليوم_فيتوريس_تشوروبليث_ريندير": "folium.features.Choropleth.render",
    "فوليوم_فيتوريس_توبو_جسون": "folium.features.TopoJson",
    "فوليوم_فيتوريس_توبو_جسون_جلب_باوندس": "folium.features.TopoJson.get_bounds",
    "فوليوم_فيتوريس_توبو_جسون_ريندير": "folium.features.TopoJson.render",
    "فوليوم_فيتوريس_توبو_جسون_ستيل_بيانات": "folium.features.TopoJson.style_data",
    "فوليوم_فيتوريس_جيو_جسون": "folium.features.GeoJson",
    "فوليوم_فيتوريس_جيو_جسون_بروسيس_بيانات": "folium.features.GeoJson.process_data",
    "فوليوم_فيتوريس_جيو_جسون_بوبوب": "folium.features.GeoJsonPopup",
    "فوليوم_فيتوريس_جيو_جسون_تولتيب": "folium.features.GeoJsonTooltip",
    "فوليوم_فيتوريس_جيو_جسون_جد_يدينتيفير": "folium.features.GeoJson.find_identifier",
    "فوليوم_فيتوريس_جيو_جسون_جلب_جيوجسون_فروم_ويب": "folium.features.GeoJson.get_geojson_from_web",
    "فوليوم_فيتوريس_جيو_جسون_ديتيل": "folium.features.GeoJsonDetail",
    "فوليوم_فيتوريس_جيو_جسون_ديتيل_ريندير": "folium.features.GeoJsonDetail.render",
    "فوليوم_فيتوريس_جيو_جسون_ديتيل_وارن_فور_جيوميتري_كوليكتيونس": "folium.features.GeoJsonDetail.warn_for_geometry_collections",
    "فوليوم_فيتوريس_جيو_جسون_ريندير": "folium.features.GeoJson.render",
    "فوليوم_فيتوريس_جيو_جسون_ستيل_مابير": "folium.features.GeoJsonStyleMapper",
    "فوليوم_فيتوريس_جيو_جسون_ستيل_مابير_جلب_ستيل_طبّق": "folium.features.GeoJsonStyleMapper.get_style_map",
    "فوليوم_فيتوريس_جيو_جسون_ستيل_مابير_جلب_فيتور_يد": "folium.features.GeoJsonStyleMapper.get_feature_id",
    "فوليوم_فيتوريس_جيو_جسون_ستيل_مابير_جلب_هيغليغت_طبّق": "folium.features.GeoJsonStyleMapper.get_highlight_map",
    "فوليوم_فيتوريس_جيو_جسون_كونفيرت_إلى_فيتور_كوليكتيون": "folium.features.GeoJson.convert_to_feature_collection",
    "فوليوم_فيتوريس_ديف_يكون": "folium.features.DivIcon",
    "فوليوم_فيتوريس_ريجولار_بوليجون_ماركير": "folium.features.RegularPolygonMarker",
    "فوليوم_فيتوريس_فيجا": "folium.features.Vega",
    "فوليوم_فيتوريس_فيجا_ريندير": "folium.features.Vega.render",
    "فوليوم_فيتوريس_فيجا_ليت": "folium.features.VegaLite",
    "فوليوم_فيتوريس_فيجا_ليت_ريندير": "folium.features.VegaLite.render",
    "فوليوم_فيتوريس_كليك_فور_لات_لنج": "folium.features.ClickForLatLng",
    "فوليوم_فيتوريس_كليك_فور_ماركير": "folium.features.ClickForMarker",
    "فوليوم_فيتوريس_كوستوم_يكون": "folium.features.CustomIcon",
    "فوليوم_فيتوريس_كولور_سطر": "folium.features.ColorLine",
    "فوليوم_فيتوريس_كونترول": "folium.features.Control",
    "فوليوم_فيتوريس_لات_لنج_بوبوب": "folium.features.LatLngPopup",
    "فوليوم_فيكتور_ليرس_أساس_مولتي_لوكاتيون": "folium.vector_layers.BaseMultiLocation",
    "فوليوم_فيكتور_ليرس_بولي_سطر": "folium.vector_layers.PolyLine",
    "فوليوم_فيكتور_ليرس_بوليجون": "folium.vector_layers.Polygon",
    "فوليوم_فيكتور_ليرس_ريكتانجل": "folium.vector_layers.Rectangle",
    "فوليوم_فيكتور_ليرس_سيركل": "folium.vector_layers.Circle",
    "فوليوم_فيكتور_ليرس_سيركل_ماركير": "folium.vector_layers.CircleMarker",
    "فوليوم_فيكتور_ليرس_مسار_خيارات": "folium.vector_layers.path_options",
    "فوليوم_وتيليتيس_احذف_يمبتي": "folium.utilities.remove_empty",
    "فوليوم_وتيليتيس_بارس_خيارات": "folium.utilities.parse_options",
    "فوليوم_وتيليتيس_بارس_فونت_حجم": "folium.utilities.parse_font_size",
    "فوليوم_وتيليتيس_تكرار_كوردس": "folium.utilities.iter_coords",
    "فوليوم_وتيليتيس_تيمب_هتمل_فيليباث": "folium.utilities.temp_html_filepath",
    "فوليوم_وتيليتيس_جافاسكريبت_يدينتيفير_مسار_إلى_اري_نوتاتيون": "folium.utilities.javascript_identifier_path_to_array_notation",
    "فوليوم_وتيليتيس_جس_كود": "folium.utilities.JsCode",
    "فوليوم_وتيليتيس_جلب_اند_اسيرت_فيجور_روت": "folium.utilities.get_and_assert_figure_root",
    "فوليوم_وتيليتيس_جلب_باوندس": "folium.utilities.get_bounds",
    "فوليوم_وتيليتيس_جلب_وبج_ين_وبير_تري": "folium.utilities.get_obj_in_upper_tree",
    "فوليوم_وتيليتيس_ديب_انسخ": "folium.utilities.deep_copy",
    "فوليوم_وتيليتيس_فاليدات_لوكاتيون": "folium.utilities.validate_location",
    "فوليوم_وتيليتيس_فاليدات_لوكاتيونس": "folium.utilities.validate_locations",
    "فوليوم_وتيليتيس_فاليدات_مولتي_لوكاتيونس": "folium.utilities.validate_multi_locations",
    "فوليوم_وتيليتيس_كاميليز": "folium.utilities.camelize",
    "فوليوم_وتيليتيس_كومبار_رينديريد": "folium.utilities.compare_rendered",
    "فوليوم_وتيليتيس_ميركاتور_ترانسفورم": "folium.utilities.mercator_transform",
    "فوليوم_وتيليتيس_نورماليز": "folium.utilities.normalize",
    "فوليوم_وتيليتيس_نورماليز_باوندس_نوع": "folium.utilities.normalize_bounds_type",
    "فوليوم_وتيليتيس_يسكاب_باكتيكس": "folium.utilities.escape_backticks",
    "فوليوم_وتيليتيس_يسكاب_داوبل_كوتيس": "folium.utilities.escape_double_quotes",
    "فوليوم_وتيليتيس_يف_بانداس_دف_كونفيرت_إلى_نومبي": "folium.utilities.if_pandas_df_convert_to_numpy",
    "فوليوم_وتيليتيس_يماج_إلى_ورل": "folium.utilities.image_to_url",
    "فوليوم_يليمينتس_JSCSS_ميكسين": "folium.elements.JSCSSMixin",
    "فوليوم_يليمينتس_JSCSS_ميكسين_أضف_جس_لينك": "folium.elements.JSCSSMixin.add_js_link",
    "فوليوم_يليمينتس_JSCSS_ميكسين_أضف_كس_لينك": "folium.elements.JSCSSMixin.add_css_link",
    "فوليوم_يليمينتس_JSCSS_ميكسين_ريندير": "folium.elements.JSCSSMixin.render",
    "فوليوم_يليمينتس_تضمين_ستاتيمينت": "folium.elements.IncludeStatement",
    "فوليوم_يليمينتس_تضمين_ستاتيمينت_ريندير": "folium.elements.IncludeStatement.render",
    "فوليوم_يليمينتس_ليفليت_ميثود": "folium.elements.leaflet_method",
    "فوليوم_يليمينتس_ميثود_استدعاء": "folium.elements.MethodCall",
    "فوليوم_يليمينتس_يفينت_هاندلير": "folium.elements.EventHandler",
    "فوليوم_يليمينتس_يليمينت_أضف_إلى_يليمينت": "folium.elements.ElementAddToElement",
    "فوليوم_يليمينتس_يليمينت_أضف_إلى_يليمينت_ريندير": "folium.elements.ElementAddToElement.render",
}

FOLIUM_CONSTS = {
    "فوليوم_طبّق_TYPE_تشيكينج": "folium.map.TYPE_CHECKING",
    "فوليوم_وتيليتيس_TYPE_تشيكينج": "folium.utilities.TYPE_CHECKING",
}

IMPORT_MODULES = ['folium', 'folium.elements', 'folium.features', 'folium.folium', 'folium.font_awesome', 'folium.map', 'folium.plugins.antpath', 'folium.plugins.beautify_icon', 'folium.plugins.boat_marker', 'folium.plugins.draw', 'folium.plugins.dual_map', 'folium.plugins.encoded', 'folium.plugins.fast_marker_cluster', 'folium.plugins.feature_group_sub_group', 'folium.plugins.float_image', 'folium.plugins.fullscreen', 'folium.plugins.geocoder', 'folium.plugins.geoman', 'folium.plugins.groupedlayercontrol', 'folium.plugins.heat_map', 'folium.plugins.heat_map_withtime', 'folium.plugins.locate_control', 'folium.plugins.marker_cluster', 'folium.plugins.measure_control', 'folium.plugins.minimap', 'folium.plugins.mouse_position', 'folium.plugins.overlapping_marker_spiderfier', 'folium.plugins.pattern', 'folium.plugins.polyline_decorator', 'folium.plugins.polyline_offset', 'folium.plugins.polyline_text_path', 'folium.plugins.realtime', 'folium.plugins.scroll_zoom_toggler', 'folium.plugins.search', 'folium.plugins.semicircle', 'folium.plugins.side_by_side', 'folium.plugins.tag_filter_button', 'folium.plugins.terminator', 'folium.plugins.time_slider_choropleth', 'folium.plugins.timeline', 'folium.plugins.timestamped_geo_json', 'folium.plugins.timestamped_wmstilelayer', 'folium.plugins.treelayercontrol', 'folium.plugins.vectorgrid_protobuf', 'folium.plugins.webgl_earth', 'folium.raster_layers', 'folium.template', 'folium.utilities', 'folium.vector_layers']
IMPORT_CHECK = r"(?<![\w.])(?:folium)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FOLIUM_HELP = [
    "# folium - الخرائط",
]

_FOLIUM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _folium_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FOLIUM_CONSTS:
        return FOLIUM_CONSTS[word]
    if word in FOLIUM_FUNCS:
        return FOLIUM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FOLIUM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FOLIUM_TOKEN.sub(_folium_replace, text)
