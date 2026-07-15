import mne
from mne_bids import BIDSPath, read_raw_bids


bids_root = "ds002778-master"


# Healthy control
bids_path_hc = BIDSPath(
    root=bids_root,
    subject="hc1",
    session="hc",
    task="rest",
    datatype="eeg"
)


# Parkinson OFF medication
bids_path_pd_off = BIDSPath(
    root=bids_root,
    subject="pd17",
    session="off",
    task="rest",
    datatype="eeg"
)


# Parkinson ON medication
bids_path_pd_on = BIDSPath(
    root=bids_root,
    subject="pd17",
    session="on",
    task="rest",
    datatype="eeg"
)


# Load data

raw_hc = read_raw_bids(
    bids_path=bids_path_hc
)

raw_pd_off = read_raw_bids(
    bids_path=bids_path_pd_off
)

raw_pd_on = read_raw_bids(
    bids_path=bids_path_pd_on
)


print("Healthy control")
print(raw_hc)

print("\nParkinson OFF")
print(raw_pd_off)

print("\nParkinson ON")
print(raw_pd_on)

print(raw_hc.info["sfreq"])

print(raw_hc.ch_names)
print(raw_hc.times[-1])
raw_hc.load_data()
raw_pd_off.load_data()
raw_pd_on.load_data()


