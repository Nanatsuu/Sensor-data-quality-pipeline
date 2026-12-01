import numpy as np
import pandas as pd


def generate_sensor_data(sensor_name, mean, std, n=1000):
    """Generate n minutes of simulated readings for one sensor."""
    timestamps = pd.date_range('2026-01-01', periods=n, freq='min')
    values = np.random.normal(mean, std, n)
    return pd.DataFrame({'Timestamp': timestamps,
                         'Sensor': sensor_name,
                         'Value': values})


def inject_errors(df, n_missing=50, n_spikes=40):
    """Add missing values and spikes at random rows and log which rows were changed."""
    df = df.copy()
    chosen = np.random.choice(df.index, size=n_missing + n_spikes, replace=False)
    nan_indices = chosen[:n_missing]
    spike_indices = chosen[n_missing:]

    df['injected_error'] = 'ok'
    df.loc[nan_indices, 'Value'] = np.nan
    df.loc[spike_indices, 'Value'] += np.random.normal(10, 2, size=len(spike_indices))
    df.loc[nan_indices, 'injected_error'] = 'missing'
    df.loc[spike_indices, 'injected_error'] = 'spike'
    return df


if __name__ == "__main__":
    sensor_a = generate_sensor_data('A', 21, 0.5)
    sensor_b = generate_sensor_data('B', 45, 1.5)
    sensor_c = generate_sensor_data('C', 30, 1.0)
    df = pd.concat([sensor_a, sensor_b, sensor_c], ignore_index=True)

    df_broken = inject_errors(df)
    df_broken.to_csv('measurements.csv', index=False)

    print(df_broken.shape)
    print(df_broken['injected_error'].value_counts())
    print(df_broken['Value'].isna().sum())