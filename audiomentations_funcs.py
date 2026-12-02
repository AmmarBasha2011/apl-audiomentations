"""مولّد تلقائياً — مكتبة audiomentations لـ APL.

تعزيز الصوت.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية audiomentations، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AUDIOMENTATIONS_FUNCS = {
    "أوديومينتيشنز_اوجمينتاتيونس_أساس_بوتيرورد_صفّي_أساس_بوتيرورث_صفّي": "audiomentations.augmentations.base_butterword_filter.BaseButterworthFilter",
    "أوديومينتيشنز_اوجمينتاتيونس_أساس_بوتيرورد_صفّي_أساس_بوتيرورث_صفّي_ابلي": "audiomentations.augmentations.base_butterword_filter.BaseButterworthFilter.apply",
    "أوديومينتيشنز_اوجمينتاتيونس_أساس_بوتيرورد_صفّي_أساس_بوتيرورث_صفّي_راندوميز_باراميتيرس": "audiomentations.augmentations.base_butterword_filter.BaseButterworthFilter.randomize_parameters",
    "أوديومينتيشنز_اوجمينتاتيونس_أساس_بوتيرورد_صفّي_أساس_بوتيرورث_صفّي_ينيتياليز_تو_سيديد_صفّي": "audiomentations.augmentations.base_butterword_filter.BaseButterworthFilter.initialize_two_sided_filter",
    "أوديومينتيشنز_اوجمينتاتيونس_أساس_بوتيرورد_صفّي_أساس_بوتيرورث_صفّي_ينيتياليز_واحد_سيديد_صفّي": "audiomentations.augmentations.base_butterword_filter.BaseButterworthFilter.initialize_one_sided_filter",
    "أوديومينتيشنز_اوجمينتاتيونس_أضف_باكجراوند_نويس_أضف_باكجراوند_نويس": "audiomentations.augmentations.add_background_noise.AddBackgroundNoise",
    "أوديومينتيشنز_اوجمينتاتيونس_أضف_باكجراوند_نويس_أضف_باكجراوند_نويس_ابلي": "audiomentations.augmentations.add_background_noise.AddBackgroundNoise.apply",
    "أوديومينتيشنز_اوجمينتاتيونس_أضف_باكجراوند_نويس_أضف_باكجراوند_نويس_راندوميز_باراميتيرس": "audiomentations.augmentations.add_background_noise.AddBackgroundNoise.randomize_parameters",
    "أوديومينتيشنز_اوجمينتاتيونس_أضف_جاوسيان_سنر_أضف_جاوسيان_SNR": "audiomentations.augmentations.add_gaussian_snr.AddGaussianSNR",
    "أوديومينتيشنز_اوجمينتاتيونس_أضف_جاوسيان_سنر_أضف_جاوسيان_SNR_ابلي": "audiomentations.augmentations.add_gaussian_snr.AddGaussianSNR.apply",
    "أوديومينتيشنز_اوجمينتاتيونس_أضف_جاوسيان_سنر_أضف_جاوسيان_SNR_راندوميز_باراميتيرس": "audiomentations.augmentations.add_gaussian_snr.AddGaussianSNR.randomize_parameters",
    "أوديومينتيشنز_اوجمينتاتيونس_أضف_جاوسيان_نويس_أضف_جاوسيان_نويس": "audiomentations.augmentations.add_gaussian_noise.AddGaussianNoise",
    "أوديومينتيشنز_اوجمينتاتيونس_أضف_جاوسيان_نويس_أضف_جاوسيان_نويس_ابلي": "audiomentations.augmentations.add_gaussian_noise.AddGaussianNoise.apply",
    "أوديومينتيشنز_اوجمينتاتيونس_أضف_جاوسيان_نويس_أضف_جاوسيان_نويس_راندوميز_باراميتيرس": "audiomentations.augmentations.add_gaussian_noise.AddGaussianNoise.randomize_parameters",
    "أوديومينتيشنز_اوجمينتاتيونس_أضف_شورت_نويسيس_أضف_شورت_نويسيس": "audiomentations.augmentations.add_short_noises.AddShortNoises",
    "أوديومينتيشنز_اوجمينتاتيونس_أضف_شورت_نويسيس_أضف_شورت_نويسيس_ابلي": "audiomentations.augmentations.add_short_noises.AddShortNoises.apply",
    "أوديومينتيشنز_اوجمينتاتيونس_أضف_شورت_نويسيس_أضف_شورت_نويسيس_راندوميز_باراميتيرس": "audiomentations.augmentations.add_short_noises.AddShortNoises.randomize_parameters",
    "أوديومينتيشنز_اوجمينتاتيونس_أضف_كولور_نويس_أضف_كولور_نويس": "audiomentations.augmentations.add_color_noise.AddColorNoise",
    "أوديومينتيشنز_اوجمينتاتيونس_أضف_كولور_نويس_أضف_كولور_نويس_ابلي": "audiomentations.augmentations.add_color_noise.AddColorNoise.apply",
    "أوديومينتيشنز_اوجمينتاتيونس_أضف_كولور_نويس_أضف_كولور_نويس_راندوميز_باراميتيرس": "audiomentations.augmentations.add_color_noise.AddColorNoise.randomize_parameters",
    "أوديومينتيشنز_اوجمينتاتيونس_أضف_كولور_نويس_جينيرات_ديكينج_وهيت_نويس": "audiomentations.augmentations.add_color_noise.generate_decaying_white_noise",
    "أوديومينتيشنز_اوجمينتاتيونس_أضف_كولور_نويس_ديكي_إلى_بيتا": "audiomentations.augmentations.add_color_noise.decay_to_beta",
    "أوديومينتيشنز_اوجمينتاتيونس_ابلي_يمبولس_ريسبونس_ابلي_يمبولس_ريسبونس": "audiomentations.augmentations.apply_impulse_response.ApplyImpulseResponse",
    "أوديومينتيشنز_اوجمينتاتيونس_ابلي_يمبولس_ريسبونس_ابلي_يمبولس_ريسبونس_ابلي": "audiomentations.augmentations.apply_impulse_response.ApplyImpulseResponse.apply",
    "أوديومينتيشنز_اوجمينتاتيونس_ابلي_يمبولس_ريسبونس_ابلي_يمبولس_ريسبونس_راندوميز_باراميتيرس": "audiomentations.augmentations.apply_impulse_response.ApplyImpulseResponse.randomize_parameters",
    "أوديومينتيشنز_اوجمينتاتيونس_ادجوست_دوراتيون_ادجوست_دوراتيون": "audiomentations.augmentations.adjust_duration.AdjustDuration",
    "أوديومينتيشنز_اوجمينتاتيونس_ادجوست_دوراتيون_ادجوست_دوراتيون_ابلي": "audiomentations.augmentations.adjust_duration.AdjustDuration.apply",
    "أوديومينتيشنز_اوجمينتاتيونس_اعكس_اعكس": "audiomentations.augmentations.reverse.Reverse",
    "أوديومينتيشنز_اوجمينتاتيونس_اعكس_اعكس_ابلي": "audiomentations.augmentations.reverse.Reverse.apply",
    "أوديومينتيشنز_اوجمينتاتيونس_الياسينج_الياسينج": "audiomentations.augmentations.aliasing.Aliasing",
    "أوديومينتيشنز_اوجمينتاتيونس_الياسينج_الياسينج_ابلي": "audiomentations.augmentations.aliasing.Aliasing.apply",
    "أوديومينتيشنز_اوجمينتاتيونس_الياسينج_الياسينج_راندوميز_باراميتيرس": "audiomentations.augmentations.aliasing.Aliasing.randomize_parameters",
    "أوديومينتيشنز_اوجمينتاتيونس_بادينج_بادينج": "audiomentations.augmentations.padding.Padding",
    "أوديومينتيشنز_اوجمينتاتيونس_بادينج_بادينج_ابلي": "audiomentations.augmentations.padding.Padding.apply",
    "أوديومينتيشنز_اوجمينتاتيونس_بادينج_بادينج_راندوميز_باراميتيرس": "audiomentations.augmentations.padding.Padding.randomize_parameters",
    "أوديومينتيشنز_اوجمينتاتيونس_باند_إيقاف_صفّي_باند_إيقاف_صفّي": "audiomentations.augmentations.band_stop_filter.BandStopFilter",
    "أوديومينتيشنز_اوجمينتاتيونس_باند_باس_صفّي_باند_باس_صفّي": "audiomentations.augmentations.band_pass_filter.BandPassFilter",
    "أوديومينتيشنز_اوجمينتاتيونس_بولاريتي_ينفيرسيون_بولاريتي_ينفيرسيون": "audiomentations.augmentations.polarity_inversion.PolarityInversion",
    "أوديومينتيشنز_اوجمينتاتيونس_بولاريتي_ينفيرسيون_بولاريتي_ينفيرسيون_ابلي": "audiomentations.augmentations.polarity_inversion.PolarityInversion.apply",
    "أوديومينتيشنز_اوجمينتاتيونس_بولاريتي_ينفيرسيون_بولاريتي_ينفيرسيون_راندوميز_باراميتيرس": "audiomentations.augmentations.polarity_inversion.PolarityInversion.randomize_parameters",
    "أوديومينتيشنز_اوجمينتاتيونس_بيت_كروش_بيت_كروش": "audiomentations.augmentations.bit_crush.BitCrush",
    "أوديومينتيشنز_اوجمينتاتيونس_بيت_كروش_بيت_كروش_ابلي": "audiomentations.augmentations.bit_crush.BitCrush.apply",
    "أوديومينتيشنز_اوجمينتاتيونس_بيت_كروش_بيت_كروش_راندوميز_باراميتيرس": "audiomentations.augmentations.bit_crush.BitCrush.randomize_parameters",
    "أوديومينتيشنز_اوجمينتاتيونس_بيتش_شيفت_بيتش_شيفت": "audiomentations.augmentations.pitch_shift.PitchShift",
    "أوديومينتيشنز_اوجمينتاتيونس_بيتش_شيفت_بيتش_شيفت_ابلي": "audiomentations.augmentations.pitch_shift.PitchShift.apply",
    "أوديومينتيشنز_اوجمينتاتيونس_بيتش_شيفت_بيتش_شيفت_راندوميز_باراميتيرس": "audiomentations.augmentations.pitch_shift.PitchShift.randomize_parameters",
    "أوديومينتيشنز_اوجمينتاتيونس_بيكينج_صفّي_بيكينج_صفّي": "audiomentations.augmentations.peaking_filter.PeakingFilter",
    "أوديومينتيشنز_اوجمينتاتيونس_بيكينج_صفّي_بيكينج_صفّي_ابلي": "audiomentations.augmentations.peaking_filter.PeakingFilter.apply",
    "أوديومينتيشنز_اوجمينتاتيونس_بيكينج_صفّي_بيكينج_صفّي_راندوميز_باراميتيرس": "audiomentations.augmentations.peaking_filter.PeakingFilter.randomize_parameters",
    "أوديومينتيشنز_اوجمينتاتيونس_تانه_ديستورتيون_تانه_ديستورتيون": "audiomentations.augmentations.tanh_distortion.TanhDistortion",
    "أوديومينتيشنز_اوجمينتاتيونس_تانه_ديستورتيون_تانه_ديستورتيون_ابلي": "audiomentations.augmentations.tanh_distortion.TanhDistortion.apply",
    "أوديومينتيشنز_اوجمينتاتيونس_تانه_ديستورتيون_تانه_ديستورتيون_راندوميز_باراميتيرس": "audiomentations.augmentations.tanh_distortion.TanhDistortion.randomize_parameters",
    "أوديومينتيشنز_اوجمينتاتيونس_تريم_تريم": "audiomentations.augmentations.trim.Trim",
    "أوديومينتيشنز_اوجمينتاتيونس_تريم_تريم_ابلي": "audiomentations.augmentations.trim.Trim.apply",
    "أوديومينتيشنز_اوجمينتاتيونس_جين_ترانسيتيون_جلب_فاد_ماسك": "audiomentations.augmentations.gain_transition.get_fade_mask",
    "أوديومينتيشنز_اوجمينتاتيونس_جين_ترانسيتيون_جين_ترانسيتيون": "audiomentations.augmentations.gain_transition.GainTransition",
    "أوديومينتيشنز_اوجمينتاتيونس_جين_ترانسيتيون_جين_ترانسيتيون_ابلي": "audiomentations.augmentations.gain_transition.GainTransition.apply",
    "أوديومينتيشنز_اوجمينتاتيونس_جين_ترانسيتيون_جين_ترانسيتيون_راندوميز_باراميتيرس": "audiomentations.augmentations.gain_transition.GainTransition.randomize_parameters",
    "أوديومينتيشنز_اوجمينتاتيونس_جين_جين": "audiomentations.augmentations.gain.Gain",
    "أوديومينتيشنز_اوجمينتاتيونس_جين_جين_ابلي": "audiomentations.augmentations.gain.Gain.apply",
    "أوديومينتيشنز_اوجمينتاتيونس_جين_جين_راندوميز_باراميتيرس": "audiomentations.augmentations.gain.Gain.randomize_parameters",
    "أوديومينتيشنز_اوجمينتاتيونس_روم_سيمولاتور_روم_سيمولاتور": "audiomentations.augmentations.room_simulator.RoomSimulator",
    "أوديومينتيشنز_اوجمينتاتيونس_روم_سيمولاتور_روم_سيمولاتور_ابلي": "audiomentations.augmentations.room_simulator.RoomSimulator.apply",
    "أوديومينتيشنز_اوجمينتاتيونس_روم_سيمولاتور_روم_سيمولاتور_راندوميز_باراميتيرس": "audiomentations.augmentations.room_simulator.RoomSimulator.randomize_parameters",
    "أوديومينتيشنز_اوجمينتاتيونس_ريسامبل_ريسامبل": "audiomentations.augmentations.resample.Resample",
    "أوديومينتيشنز_اوجمينتاتيونس_ريسامبل_ريسامبل_ابلي": "audiomentations.augmentations.resample.Resample.apply",
    "أوديومينتيشنز_اوجمينتاتيونس_ريسامبل_ريسامبل_راندوميز_باراميتيرس": "audiomentations.augmentations.resample.Resample.randomize_parameters",
    "أوديومينتيشنز_اوجمينتاتيونس_سيفين_باند_باراميتريك_يق_سيفين_باند_باراميتريك_EQ": "audiomentations.augmentations.seven_band_parametric_eq.SevenBandParametricEQ",
    "أوديومينتيشنز_اوجمينتاتيونس_سيفين_باند_باراميتريك_يق_سيفين_باند_باراميتريك_EQ_ابلي": "audiomentations.augmentations.seven_band_parametric_eq.SevenBandParametricEQ.apply",
    "أوديومينتيشنز_اوجمينتاتيونس_سيفين_باند_باراميتريك_يق_سيفين_باند_باراميتريك_EQ_راندوميز_باراميتيرس": "audiomentations.augmentations.seven_band_parametric_eq.SevenBandParametricEQ.randomize_parameters",
    "أوديومينتيشنز_اوجمينتاتيونس_شيفت_شيفت": "audiomentations.augmentations.shift.Shift",
    "أوديومينتيشنز_اوجمينتاتيونس_شيفت_شيفت_ابلي": "audiomentations.augmentations.shift.Shift.apply",
    "أوديومينتيشنز_اوجمينتاتيونس_شيفت_شيفت_راندوميز_باراميتيرس": "audiomentations.augmentations.shift.Shift.randomize_parameters",
    "أوديومينتيشنز_اوجمينتاتيونس_كرر_جزء_كرر_جزء": "audiomentations.augmentations.repeat_part.RepeatPart",
    "أوديومينتيشنز_اوجمينتاتيونس_كرر_جزء_كرر_جزء_ابلي": "audiomentations.augmentations.repeat_part.RepeatPart.apply",
    "أوديومينتيشنز_اوجمينتاتيونس_كرر_جزء_كرر_جزء_راندوميز_باراميتيرس": "audiomentations.augmentations.repeat_part.RepeatPart.randomize_parameters",
    "أوديومينتيشنز_اوجمينتاتيونس_كرر_جزء_كرر_جزء_فريز_باراميتيرس": "audiomentations.augmentations.repeat_part.RepeatPart.freeze_parameters",
    "أوديومينتيشنز_اوجمينتاتيونس_كرر_جزء_كرر_جزء_ونفريز_باراميتيرس": "audiomentations.augmentations.repeat_part.RepeatPart.unfreeze_parameters",
    "أوديومينتيشنز_اوجمينتاتيونس_كليب_كليب": "audiomentations.augmentations.clip.Clip",
    "أوديومينتيشنز_اوجمينتاتيونس_كليب_كليب_ابلي": "audiomentations.augmentations.clip.Clip.apply",
    "أوديومينتيشنز_اوجمينتاتيونس_كليبينج_ديستورتيون_كليبينج_ديستورتيون": "audiomentations.augmentations.clipping_distortion.ClippingDistortion",
    "أوديومينتيشنز_اوجمينتاتيونس_كليبينج_ديستورتيون_كليبينج_ديستورتيون_ابلي": "audiomentations.augmentations.clipping_distortion.ClippingDistortion.apply",
    "أوديومينتيشنز_اوجمينتاتيونس_كليبينج_ديستورتيون_كليبينج_ديستورتيون_راندوميز_باراميتيرس": "audiomentations.augmentations.clipping_distortion.ClippingDistortion.randomize_parameters",
    "أوديومينتيشنز_اوجمينتاتيونس_لامبدا_ترانسفورم_لامبدا": "audiomentations.augmentations.lambda_transform.Lambda",
    "أوديومينتيشنز_اوجمينتاتيونس_لامبدا_ترانسفورم_لامبدا_ابلي": "audiomentations.augmentations.lambda_transform.Lambda.apply",
    "أوديومينتيشنز_اوجمينتاتيونس_لاودنيس_نورماليزاتيون_لاودنيس_نورماليزاتيون": "audiomentations.augmentations.loudness_normalization.LoudnessNormalization",
    "أوديومينتيشنز_اوجمينتاتيونس_لاودنيس_نورماليزاتيون_لاودنيس_نورماليزاتيون_ابلي": "audiomentations.augmentations.loudness_normalization.LoudnessNormalization.apply",
    "أوديومينتيشنز_اوجمينتاتيونس_لاودنيس_نورماليزاتيون_لاودنيس_نورماليزاتيون_راندوميز_باراميتيرس": "audiomentations.augmentations.loudness_normalization.LoudnessNormalization.randomize_parameters",
    "أوديومينتيشنز_اوجمينتاتيونس_لو_باس_صفّي_لو_باس_صفّي": "audiomentations.augmentations.low_pass_filter.LowPassFilter",
    "أوديومينتيشنز_اوجمينتاتيونس_لو_شيلف_صفّي_لو_شيلف_صفّي": "audiomentations.augmentations.low_shelf_filter.LowShelfFilter",
    "أوديومينتيشنز_اوجمينتاتيونس_لو_شيلف_صفّي_لو_شيلف_صفّي_ابلي": "audiomentations.augmentations.low_shelf_filter.LowShelfFilter.apply",
    "أوديومينتيشنز_اوجمينتاتيونس_لو_شيلف_صفّي_لو_شيلف_صفّي_راندوميز_باراميتيرس": "audiomentations.augmentations.low_shelf_filter.LowShelfFilter.randomize_parameters",
    "أوديومينتيشنز_اوجمينتاتيونس_ليميتير_ليميتير": "audiomentations.augmentations.limiter.Limiter",
    "أوديومينتيشنز_اوجمينتاتيونس_ليميتير_ليميتير_ابلي": "audiomentations.augmentations.limiter.Limiter.apply",
    "أوديومينتيشنز_اوجمينتاتيونس_ليميتير_ليميتير_راندوميز_باراميتيرس": "audiomentations.augmentations.limiter.Limiter.randomize_parameters",
    "أوديومينتيشنز_اوجمينتاتيونس_ليميتير_ليميتير_كونفيرت_وقت_إلى_كويفيسينت": "audiomentations.augmentations.limiter.Limiter.convert_time_to_coefficient",
    "أوديومينتيشنز_اوجمينتاتيونس_مب_3_كومبريسيون_مب_3_كومبريسيون": "audiomentations.augmentations.mp3_compression.Mp3Compression",
    "أوديومينتيشنز_اوجمينتاتيونس_مب_3_كومبريسيون_مب_3_كومبريسيون_ابلي": "audiomentations.augmentations.mp3_compression.Mp3Compression.apply",
    "أوديومينتيشنز_اوجمينتاتيونس_مب_3_كومبريسيون_مب_3_كومبريسيون_ابلي_بيدوب": "audiomentations.augmentations.mp3_compression.Mp3Compression.apply_pydub",
    "أوديومينتيشنز_اوجمينتاتيونس_مب_3_كومبريسيون_مب_3_كومبريسيون_ابلي_فاست_مب_3_اوجمينت": "audiomentations.augmentations.mp3_compression.Mp3Compression.apply_fast_mp3_augment",
    "أوديومينتيشنز_اوجمينتاتيونس_مب_3_كومبريسيون_مب_3_كومبريسيون_ابلي_لامينك": "audiomentations.augmentations.mp3_compression.Mp3Compression.apply_lameenc",
    "أوديومينتيشنز_اوجمينتاتيونس_مب_3_كومبريسيون_مب_3_كومبريسيون_راندوميز_باراميتيرس": "audiomentations.augmentations.mp3_compression.Mp3Compression.randomize_parameters",
    "أوديومينتيشنز_اوجمينتاتيونس_مب_3_كومبريسيون_مب_3_كومبريسيون_ميب_بر_جين": "audiomentations.augmentations.mp3_compression.Mp3Compression.maybe_pre_gain",
    "أوديومينتيشنز_اوجمينتاتيونس_مب_3_كومبريسيون_مب_3_كومبريسيون_ميب_بوست_جين": "audiomentations.augmentations.mp3_compression.Mp3Compression.maybe_post_gain",
    "أوديومينتيشنز_اوجمينتاتيونس_نورماليز_نورماليز": "audiomentations.augmentations.normalize.Normalize",
    "أوديومينتيشنز_اوجمينتاتيونس_نورماليز_نورماليز_ابلي": "audiomentations.augmentations.normalize.Normalize.apply",
    "أوديومينتيشنز_اوجمينتاتيونس_نورماليز_نورماليز_راندوميز_باراميتيرس": "audiomentations.augmentations.normalize.Normalize.randomize_parameters",
    "أوديومينتيشنز_اوجمينتاتيونس_هيغ_باس_صفّي_هيغ_باس_صفّي": "audiomentations.augmentations.high_pass_filter.HighPassFilter",
    "أوديومينتيشنز_اوجمينتاتيونس_هيغ_شيلف_صفّي_هيغ_شيلف_صفّي": "audiomentations.augmentations.high_shelf_filter.HighShelfFilter",
    "أوديومينتيشنز_اوجمينتاتيونس_هيغ_شيلف_صفّي_هيغ_شيلف_صفّي_ابلي": "audiomentations.augmentations.high_shelf_filter.HighShelfFilter.apply",
    "أوديومينتيشنز_اوجمينتاتيونس_هيغ_شيلف_صفّي_هيغ_شيلف_صفّي_راندوميز_باراميتيرس": "audiomentations.augmentations.high_shelf_filter.HighShelfFilter.randomize_parameters",
    "أوديومينتيشنز_اوجمينتاتيونس_وقت_ستريتش_وقت_ستريتش": "audiomentations.augmentations.time_stretch.TimeStretch",
    "أوديومينتيشنز_اوجمينتاتيونس_وقت_ستريتش_وقت_ستريتش_ابلي": "audiomentations.augmentations.time_stretch.TimeStretch.apply",
    "أوديومينتيشنز_اوجمينتاتيونس_وقت_ستريتش_وقت_ستريتش_راندوميز_باراميتيرس": "audiomentations.augmentations.time_stretch.TimeStretch.randomize_parameters",
    "أوديومينتيشنز_اوجمينتاتيونس_وقت_ماسك_وقت_ماسك": "audiomentations.augmentations.time_mask.TimeMask",
    "أوديومينتيشنز_اوجمينتاتيونس_وقت_ماسك_وقت_ماسك_ابلي": "audiomentations.augmentations.time_mask.TimeMask.apply",
    "أوديومينتيشنز_اوجمينتاتيونس_وقت_ماسك_وقت_ماسك_راندوميز_باراميتيرس": "audiomentations.augmentations.time_mask.TimeMask.randomize_parameters",
    "أوديومينتيشنز_اوجمينتاتيونس_ير_ابسوربتيون_التالي_بوير_من_2": "audiomentations.augmentations.air_absorption.next_power_of_2",
    "أوديومينتيشنز_اوجمينتاتيونس_ير_ابسوربتيون_جلب_تيمبيراتور_هوميديتي_مفتاح": "audiomentations.augmentations.air_absorption.get_temperature_humidity_key",
    "أوديومينتيشنز_اوجمينتاتيونس_ير_ابسوربتيون_ير_ابسوربتيون": "audiomentations.augmentations.air_absorption.AirAbsorption",
    "أوديومينتيشنز_اوجمينتاتيونس_ير_ابسوربتيون_ير_ابسوربتيون_ابلي": "audiomentations.augmentations.air_absorption.AirAbsorption.apply",
    "أوديومينتيشنز_اوجمينتاتيونس_ير_ابسوربتيون_ير_ابسوربتيون_راندوميز_باراميتيرس": "audiomentations.augmentations.air_absorption.AirAbsorption.randomize_parameters",
    "أوديومينتيشنز_كور_اوديو_لودينج_وتيلس_حمّل_ساوند_ملف": "audiomentations.core.audio_loading_utils.load_sound_file",
    "أوديومينتيشنز_كور_بوست_جين_بوست_جين": "audiomentations.core.post_gain.PostGain",
    "أوديومينتيشنز_كور_بوست_جين_بوست_جين_ميثود_بيك_نورماليز_دائماً": "audiomentations.core.post_gain.PostGain.method_peak_normalize_always",
    "أوديومينتيشنز_كور_بوست_جين_بوست_جين_ميثود_بيك_نورماليز_يف_تو_لاود": "audiomentations.core.post_gain.PostGain.method_peak_normalize_if_too_loud",
    "أوديومينتيشنز_كور_بوست_جين_بوست_جين_ميثود_سام_رمس": "audiomentations.core.post_gain.PostGain.method_same_rms",
    "أوديومينتيشنز_كور_بوست_جين_بوست_جين_ميثود_سام_لوفس": "audiomentations.core.post_gain.PostGain.method_same_lufs",
    "أوديومينتيشنز_كور_ترانسفورمس_ينتيرفاك_أساس_ترانسفورم": "audiomentations.core.transforms_interface.BaseTransform",
    "أوديومينتيشنز_كور_ترانسفورمس_ينتيرفاك_أساس_ترانسفورم_جلب_أساس_ينيت_ارجس": "audiomentations.core.transforms_interface.BaseTransform.get_base_init_args",
    "أوديومينتيشنز_كور_ترانسفورمس_ينتيرفاك_أساس_ترانسفورم_جلب_ترانسفورم_ينيت_ارجس": "audiomentations.core.transforms_interface.BaseTransform.get_transform_init_args",
    "أوديومينتيشنز_كور_ترانسفورمس_ينتيرفاك_أساس_ترانسفورم_جلب_كلاس_فولنام": "audiomentations.core.transforms_interface.BaseTransform.get_class_fullname",
    "أوديومينتيشنز_كور_ترانسفورمس_ينتيرفاك_أساس_ترانسفورم_سيرياليز_باراميتيرس": "audiomentations.core.transforms_interface.BaseTransform.serialize_parameters",
    "أوديومينتيشنز_كور_ترانسفورمس_ينتيرفاك_أساس_ترانسفورم_فريز_باراميتيرس": "audiomentations.core.transforms_interface.BaseTransform.freeze_parameters",
    "أوديومينتيشنز_كور_ترانسفورمس_ينتيرفاك_أساس_ترانسفورم_ونفريز_باراميتيرس": "audiomentations.core.transforms_interface.BaseTransform.unfreeze_parameters",
    "أوديومينتيشنز_كور_ترانسفورمس_ينتيرفاك_أساس_ترانسفورم_يس_سيرياليزابل": "audiomentations.core.transforms_interface.BaseTransform.is_serializable",
    "أوديومينتيشنز_كور_ترانسفورمس_ينتيرفاك_أساس_وافيفورم_ترانسفورم": "audiomentations.core.transforms_interface.BaseWaveformTransform",
    "أوديومينتيشنز_كور_ترانسفورمس_ينتيرفاك_أساس_وافيفورم_ترانسفورم_إلى_قاموس_بريفات": "audiomentations.core.transforms_interface.BaseWaveformTransform.to_dict_private",
    "أوديومينتيشنز_كور_ترانسفورمس_ينتيرفاك_أساس_وافيفورم_ترانسفورم_ابلي": "audiomentations.core.transforms_interface.BaseWaveformTransform.apply",
    "أوديومينتيشنز_كور_ترانسفورمس_ينتيرفاك_أساس_وافيفورم_ترانسفورم_جلب_كلاس_فولنام": "audiomentations.core.transforms_interface.BaseWaveformTransform.get_class_fullname",
    "أوديومينتيشنز_كور_ترانسفورمس_ينتيرفاك_أساس_وافيفورم_ترانسفورم_راندوميز_باراميتيرس": "audiomentations.core.transforms_interface.BaseWaveformTransform.randomize_parameters",
    "أوديومينتيشنز_كور_ترانسفورمس_ينتيرفاك_أساس_وافيفورم_ترانسفورم_يس_مولتيتشانيل": "audiomentations.core.transforms_interface.BaseWaveformTransform.is_multichannel",
    "أوديومينتيشنز_كور_ترانسفورمس_ينتيرفاك_كومبينيد_ميتا": "audiomentations.core.transforms_interface.CombinedMeta",
    "أوديومينتيشنز_كور_ترانسفورمس_ينتيرفاك_مولتيتشانيل_اوديو_نوت_سوبورتيد_استثناء": "audiomentations.core.transforms_interface.MultichannelAudioNotSupportedException",
    "أوديومينتيشنز_كور_ترانسفورمس_ينتيرفاك_مونو_اوديو_نوت_سوبورتيد_استثناء": "audiomentations.core.transforms_interface.MonoAudioNotSupportedException",
    "أوديومينتيشنز_كور_ترانسفورمس_ينتيرفاك_ورونج_مولتيتشانيل_اوديو_شاب": "audiomentations.core.transforms_interface.WrongMultichannelAudioShape",
    "أوديومينتيشنز_كور_سامبلينج_ويغتيد_تشويك_سامبلير": "audiomentations.core.sampling.WeightedChoiceSampler",
    "أوديومينتيشنز_كور_سامبلينج_ويغتيد_تشويك_سامبلير_عينة": "audiomentations.core.sampling.WeightedChoiceSampler.sample",
    "أوديومينتيشنز_كور_سيرياليزاتيون_جلب_الأقصر_كلاس_فولنام": "audiomentations.core.serialization.get_shortest_class_fullname",
    "أوديومينتيشنز_كور_سيرياليزاتيون_سيرياليزابل": "audiomentations.core.serialization.Serializable",
    "أوديومينتيشنز_كور_سيرياليزاتيون_سيرياليزابل_إلى_قاموس": "audiomentations.core.serialization.Serializable.to_dict",
    "أوديومينتيشنز_كور_سيرياليزاتيون_سيرياليزابل_إلى_قاموس_بريفات": "audiomentations.core.serialization.Serializable.to_dict_private",
    "أوديومينتيشنز_كور_سيرياليزاتيون_سيرياليزابل_جلب_كلاس_فولنام": "audiomentations.core.serialization.Serializable.get_class_fullname",
    "أوديومينتيشنز_كور_سيرياليزاتيون_سيرياليزابل_ميتا": "audiomentations.core.serialization.SerializableMeta",
    "أوديومينتيشنز_كور_سيرياليزاتيون_سيرياليزابل_ميتا_جلب_كلاس_فولنام": "audiomentations.core.serialization.SerializableMeta.get_class_fullname",
    "أوديومينتيشنز_كور_سيرياليزاتيون_سيرياليزابل_ميتا_يس_سيرياليزابل": "audiomentations.core.serialization.SerializableMeta.is_serializable",
    "أوديومينتيشنز_كور_سيرياليزاتيون_سيرياليزابل_يس_سيرياليزابل": "audiomentations.core.serialization.Serializable.is_serializable",
    "أوديومينتيشنز_كور_سيرياليزاتيون_شورتين_كلاس_اسم": "audiomentations.core.serialization.shorten_class_name",
    "أوديومينتيشنز_كور_كومبوسيتيون_أساس_كومبوس": "audiomentations.core.composition.BaseCompose",
    "أوديومينتيشنز_كور_كومبوسيتيون_أساس_كومبوس_إلى_قاموس_بريفات": "audiomentations.core.composition.BaseCompose.to_dict_private",
    "أوديومينتيشنز_كور_كومبوسيتيون_أساس_كومبوس_جلب_كلاس_فولنام": "audiomentations.core.composition.BaseCompose.get_class_fullname",
    "أوديومينتيشنز_كور_كومبوسيتيون_أساس_كومبوس_راندوميز_باراميتيرس": "audiomentations.core.composition.BaseCompose.randomize_parameters",
    "أوديومينتيشنز_كور_كومبوسيتيون_أساس_كومبوس_فريز_باراميتيرس": "audiomentations.core.composition.BaseCompose.freeze_parameters",
    "أوديومينتيشنز_كور_كومبوسيتيون_أساس_كومبوس_ونفريز_باراميتيرس": "audiomentations.core.composition.BaseCompose.unfreeze_parameters",
    "أوديومينتيشنز_كور_كومبوسيتيون_أساس_كومبوس_يندينتيد_ريبر": "audiomentations.core.composition.BaseCompose.indented_repr",
    "أوديومينتيشنز_كور_كومبوسيتيون_سوم_من": "audiomentations.core.composition.SomeOf",
    "أوديومينتيشنز_كور_كومبوسيتيون_سوم_من_راندوميز_باراميتيرس": "audiomentations.core.composition.SomeOf.randomize_parameters",
    "أوديومينتيشنز_كور_كومبوسيتيون_كومبوس": "audiomentations.core.composition.Compose",
    "أوديومينتيشنز_كور_كومبوسيتيون_واحد_من": "audiomentations.core.composition.OneOf",
    "أوديومينتيشنز_كور_كومبوسيتيون_واحد_من_راندوميز_باراميتيرس": "audiomentations.core.composition.OneOf.randomize_parameters",
    "أوديومينتيشنز_كور_وتيلس_ا_ويغتينج_فريكوينسي_ينفيلوب": "audiomentations.core.utils.a_weighting_frequency_envelope",
    "أوديومينتيشنز_كور_وتيلس_جد_اوديو_فيليس": "audiomentations.core.utils.find_audio_files",
    "أوديومينتيشنز_كور_وتيلس_جد_اوديو_فيليس_ين_باثس": "audiomentations.core.utils.find_audio_files_in_paths",
    "أوديومينتيشنز_كور_وتيلس_جلب_أقصى_ابس_امبليتود": "audiomentations.core.utils.get_max_abs_amplitude",
    "أوديومينتيشنز_كور_وتيلس_جلب_كروسفاد_طول": "audiomentations.core.utils.get_crossfade_length",
    "أوديومينتيشنز_كور_وتيلس_فورمات_ارجس": "audiomentations.core.utils.format_args",
    "أوديومينتيشنز_كور_وتيلس_كالكولات_ديسيريد_نويس_رمس": "audiomentations.core.utils.calculate_desired_noise_rms",
    "أوديومينتيشنز_كور_وتيلس_كالكولات_رمس": "audiomentations.core.utils.calculate_rms",
    "أوديومينتيشنز_كور_وتيلس_كالكولات_رمس_ويثاوت_سيلينك": "audiomentations.core.utils.calculate_rms_without_silence",
    "أوديومينتيشنز_كور_وتيلس_كونفيرت_ديسيبيلس_إلى_امبليتود_راتيو": "audiomentations.core.utils.convert_decibels_to_amplitude_ratio",
    "أوديومينتيشنز_كور_وتيلس_كونفيرت_عشري_سامبليس_إلى_صحيح_16": "audiomentations.core.utils.convert_float_samples_to_int16",
    "أوديومينتيشنز_كور_وتيلس_كونفيرت_فريكوينسي_إلى_ميل": "audiomentations.core.utils.convert_frequency_to_mel",
    "أوديومينتيشنز_كور_وتيلس_كونفيرت_ميل_إلى_فريكوينسي": "audiomentations.core.utils.convert_mel_to_frequency",
    "أوديومينتيشنز_كور_وتيلس_يس_وافيفورم_مولتيتشانيل": "audiomentations.core.utils.is_waveform_multichannel",
}

AUDIOMENTATIONS_CONSTS = {
    "أوديومينتيشنز_اوجمينتاتيونس_شيفت_دوراتيون_يبسيلون": "audiomentations.augmentations.shift.DURATION_EPSILON",
    "أوديومينتيشنز_اوجمينتاتيونس_كرر_جزء_دوراتيون_يبسيلون": "audiomentations.augmentations.repeat_part.DURATION_EPSILON",
    "أوديومينتيشنز_اوجمينتاتيونس_وقت_ماسك_دوراتيون_يبسيلون": "audiomentations.augmentations.time_mask.DURATION_EPSILON",
    "أوديومينتيشنز_كور_كومبوسيتيون_REPR_يندينت_STEP": "audiomentations.core.composition.REPR_INDENT_STEP",
}

IMPORT_MODULES = ['audiomentations', 'audiomentations.augmentations.add_background_noise', 'audiomentations.augmentations.add_color_noise', 'audiomentations.augmentations.add_gaussian_noise', 'audiomentations.augmentations.add_gaussian_snr', 'audiomentations.augmentations.add_short_noises', 'audiomentations.augmentations.adjust_duration', 'audiomentations.augmentations.air_absorption', 'audiomentations.augmentations.aliasing', 'audiomentations.augmentations.apply_impulse_response', 'audiomentations.augmentations.band_pass_filter', 'audiomentations.augmentations.band_stop_filter', 'audiomentations.augmentations.base_butterword_filter', 'audiomentations.augmentations.bit_crush', 'audiomentations.augmentations.clip', 'audiomentations.augmentations.clipping_distortion', 'audiomentations.augmentations.gain', 'audiomentations.augmentations.gain_transition', 'audiomentations.augmentations.high_pass_filter', 'audiomentations.augmentations.high_shelf_filter', 'audiomentations.augmentations.lambda_transform', 'audiomentations.augmentations.limiter', 'audiomentations.augmentations.loudness_normalization', 'audiomentations.augmentations.low_pass_filter', 'audiomentations.augmentations.low_shelf_filter', 'audiomentations.augmentations.mp3_compression', 'audiomentations.augmentations.normalize', 'audiomentations.augmentations.padding', 'audiomentations.augmentations.peaking_filter', 'audiomentations.augmentations.pitch_shift', 'audiomentations.augmentations.polarity_inversion', 'audiomentations.augmentations.repeat_part', 'audiomentations.augmentations.resample', 'audiomentations.augmentations.reverse', 'audiomentations.augmentations.room_simulator', 'audiomentations.augmentations.seven_band_parametric_eq', 'audiomentations.augmentations.shift', 'audiomentations.augmentations.tanh_distortion', 'audiomentations.augmentations.time_mask', 'audiomentations.augmentations.time_stretch', 'audiomentations.augmentations.trim', 'audiomentations.core.audio_loading_utils', 'audiomentations.core.composition', 'audiomentations.core.post_gain', 'audiomentations.core.sampling', 'audiomentations.core.serialization', 'audiomentations.core.transforms_interface', 'audiomentations.core.utils']
IMPORT_CHECK = r"(?<![\w.])(?:audiomentations)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AUDIOMENTATIONS_HELP = [
    "# audiomentations - تعزيز الصوت",
]

_AUDIOMENTATIONS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _audiomentations_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AUDIOMENTATIONS_CONSTS:
        return AUDIOMENTATIONS_CONSTS[word]
    if word in AUDIOMENTATIONS_FUNCS:
        return AUDIOMENTATIONS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AUDIOMENTATIONS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AUDIOMENTATIONS_TOKEN.sub(_audiomentations_replace, text)
