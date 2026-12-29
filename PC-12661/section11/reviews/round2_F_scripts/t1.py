from worm import *
# test of the DtN map on the exact solution rho_bar_0
R0 = 1.03*AA; a = .985*R0; th = np.linspace(0, np.pi, 801); Z = a*(np.sin(th)+1j*np.cos(th)); z = Z2z(Z); ht = th[1]
F0 = sum(1j/np.tanh((z+2*k*MU0)/2) for k in range(-12, 13)).real; D0 = (F0p(z)*1j*z*z/2*Z).real
S = np.sin(np.outer(np.arange(1, 41), th))*2/np.pi*ht; M = inner_dtn(a, th, 40); print('DtN residual', abs(M@(S@F0)-S@D0).max(), 'sym', abs(M-M.T).max(), 'eig min', np.linalg.eigvalsh((M+M.T)/2)[:3], ' M[k,k]-k', (np.diag(M)-np.arange(1, 41))[[0, 1, 2, 5, 10, 20, 39]])
